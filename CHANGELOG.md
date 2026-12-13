# Changelog

## [0.4.0](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/compare/v0.3.0...v0.4.0) (2026-12-13)


### Features

* Set Terraform required_version to &gt;= 1.5 ([e464402](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/e4644028fdd1c9276b9f083dfedcab6f06a34bdd))


### Bug Fixes

* **deps:** Update dependency prettier to v3.3.3 ([#190](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/190)) ([f8df8cb](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/f8df8cb9845ccfed161dc1f9dafc75981e4340bf))
* validate CloudEvent bucket and scope GCS IAM in annotate_gcs ([#457](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/457)) ([002886a](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/002886ada721a7c2bcd16debc735a1b2b52bfaf9))
* Wait 30s between CFs and CF SA roles ([#138](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/138)) ([07040b2](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/07040b2fcd0843d3d2e77ec3cf570772b8c6033b))

## [0.3.0](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/compare/v0.2.0...v0.3.0) (2024-04-29)


### Features

* add architecture diagram link ([#140](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/140)) ([3e96c59](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/3e96c5993d9eae6d65188ded7fedfb09a8d2662d))
* allow list in features parameter ([#128](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/128)) ([63ef69e](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/63ef69e3e37b5c22864966d93d1e70f6d07d2617))
* move api to project services and reduce wait ([#112](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/112)) ([56aac98](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/56aac98ebc9e2958683c0e59de707e1eecc1febe))


### Bug Fixes

* **deps:** update dependency daisyui to v4 ([#162](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/162)) ([c27c2ec](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/c27c2eca78befa0e71c7f9c8cce25995a0847a49))
* **deps:** update dependency eslint-config-prettier to v9 ([#61](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/61)) ([30ac5f2](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/30ac5f22a07b608b89a171a9f4833b3407b2fdbd))
* **deps:** Update Terraform time to ~&gt; 0.10.0 ([#126](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/126)) ([42fb307](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/42fb3079821943aa8c9c6406e3f03cbb4aea193a))
* disabling module swapper as a quick fix ([#113](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/113)) ([dbefe4d](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/dbefe4d67eec435737f38ef682fe62a4e6e79fe0))

## [0.2.0](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/compare/v0.1.2...v0.2.0) (2023-12-19)


### Features

* allow json post data ([#100](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/100)) ([cf0f484](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/cf0f4844fb85719dde0c668d2c64047a9da86a94))


### Bug Fixes

* **deps:** update module github.com/googlecloudplatform/cloud-foundation-toolkit/infra/blueprint-test to v0.8.1 ([#56](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/56)) ([2d9318d](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/2d9318de8b657ffc93a2cc1d10654f354124854c))

## [0.1.2](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/compare/v0.1.1...v0.1.2) (2023-07-26)


### Bug Fixes

* **deps:** update dependency clsx to v2 ([#51](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/51)) ([bfc7734](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/bfc7734873c032d9d63edf819bf3fbf29d426284))
* pinning google provider &lt; 4.75.0 ([#53](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/53)) ([a5d543d](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/a5d543d14fe87d8a28fbb774388d260ce3996f57))

## [0.1.1](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/compare/v0.1.0...v0.1.1) (2023-07-20)


### Bug Fixes

* Added labels to TF config ([#23](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/23)) ([c744eee](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/c744eee3001a26b0bdcb0df3e432793d22331bcd))
* change var.gcf_location to region ([#24](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/24)) ([e7cc9d3](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/e7cc9d32bb71bc87b93dfedae81243a8ee13e9cd))
* **deps:** update dependency daisyui to v3 ([#48](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/48)) ([abae46c](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/abae46c37cc385b9dd6ed30553fd54818ca9bdc5))
* fixes eventarc enablement on first deploy of cloud function ([#21](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/21)) ([bd15c4f](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/bd15c4f085f1c18d7c8ed7e8c2e79efbd8f79665))
* Removed tracing ([#27](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/27)) ([435f83a](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/435f83abb92d9f4978cddae0a5a71d250b914270))

## 0.1.0 (2023-06-22)


### Bug Fixes

* Update int.cloudbuild.yaml to use LR billing ([#17](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/17)) ([62dfef5](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/62dfef50f7b7898cf46f94e8e19b4a464255b906))
* update metadata generation and add metadata ([#9](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/9)) ([107140b](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/107140bb21b33a610288d1a392f188949b063281))
* update neos toc url ([#20](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/issues/20)) ([2a7304c](https://github.com/GoogleCloudPlatform/terraform-ml-image-annotation-gcf/commit/2a7304c71f16dc62da8a2eea37c75b2a2548cec5))
