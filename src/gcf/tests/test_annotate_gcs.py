# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from unittest.mock import MagicMock, patch
import pytest

with patch("google.cloud.logging.Client"):
    with patch("opentelemetry.exporter.cloud_trace.CloudTraceSpanExporter"):
        import main


def _make_cloud_event(bucket: str, name: str):
    event = MagicMock()
    event.data = {"bucket": bucket, "name": name}
    event.__getitem__.side_effect = lambda key: {
        "id": "evt-123",
        "type": "google.cloud.storage.object.v1.finalized",
    }[key]
    return event


def test_annotate_gcs_valid_event(monkeypatch, mocker):
    monkeypatch.setenv("INPUT_BUCKET", "trusted-input-bucket")
    monkeypatch.setenv("ANNOTATIONS_BUCKET", "annotations-bucket")

    read_mock = mocker.patch.object(
        main, "read_vision_image_from_gcs", return_value="fake-image"
    )
    annotate_mock = mocker.patch.object(
        main, "annotate_image", return_value='{"responses": []}'
    )
    write_mock = mocker.patch.object(main, "gcs_write")

    event = _make_cloud_event("trusted-input-bucket", "images/photo.jpg")
    main.annotate_gcs(event)

    read_mock.assert_called_once_with("trusted-input-bucket", "images/photo.jpg")
    annotate_mock.assert_called_once()
    write_mock.assert_called_once_with(
        "annotations-bucket", "images/photo.jpg.json", '{"responses": []}'
    )


def test_annotate_gcs_rejects_mismatched_bucket(monkeypatch, mocker):
    monkeypatch.setenv("INPUT_BUCKET", "trusted-input-bucket")
    monkeypatch.setenv("ANNOTATIONS_BUCKET", "annotations-bucket")

    read_mock = mocker.patch.object(main, "read_vision_image_from_gcs")
    annotate_mock = mocker.patch.object(main, "annotate_image")
    write_mock = mocker.patch.object(main, "gcs_write")

    event = _make_cloud_event("victim-secrets-bucket", "credentials/prod.txt")
    main.annotate_gcs(event)

    read_mock.assert_not_called()
    annotate_mock.assert_not_called()
    write_mock.assert_not_called()


def test_annotate_gcs_requires_input_bucket_env(monkeypatch, mocker):
    monkeypatch.delenv("INPUT_BUCKET", raising=False)
    monkeypatch.setenv("ANNOTATIONS_BUCKET", "annotations-bucket")

    read_mock = mocker.patch.object(main, "read_vision_image_from_gcs")
    write_mock = mocker.patch.object(main, "gcs_write")

    event = _make_cloud_event("trusted-input-bucket", "photo.jpg")
    main.annotate_gcs(event)

    read_mock.assert_not_called()
    write_mock.assert_not_called()


@pytest.mark.parametrize(
    "bad_name",
    [
        "",
        "../../other/path.jpg",
        "/leading/slash.jpg",
        "dir\\file.jpg",
        "bad\nname.jpg",
    ],
)
def test_annotate_gcs_rejects_invalid_object_name(monkeypatch, mocker, bad_name):
    monkeypatch.setenv("INPUT_BUCKET", "trusted-input-bucket")
    monkeypatch.setenv("ANNOTATIONS_BUCKET", "annotations-bucket")

    read_mock = mocker.patch.object(main, "read_vision_image_from_gcs")
    write_mock = mocker.patch.object(main, "gcs_write")

    event = _make_cloud_event("trusted-input-bucket", bad_name)
    main.annotate_gcs(event)

    read_mock.assert_not_called()
    write_mock.assert_not_called()
