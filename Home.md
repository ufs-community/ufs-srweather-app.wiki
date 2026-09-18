# Welcome to the UFS Short-Range Weather (SRW) Application Wiki!

# The UFS Short-Range Weather (SRW) Application will be deprecated on October 18, 2026.  Please see GitHub Discussion [#1388](https://github.com/ufs-community/ufs-srweather-app/discussions/1388) for more details

#### See the [SRW App v3.0.0 release page](https://github.com/ufs-community/ufs-srweather-app/releases/tag/ufs-srw-v3.0.0) for information on the most recent SRW App release, which took place on April 9, 2025. It corresponds to the [ufs-srw-v3.0.0](https://github.com/ufs-community/ufs-srweather-app/tree/release/public-v3.0.0) tag (8e81afd) of the [release/public-v3.0.0](https://github.com/ufs-community/ufs-srweather-app/tree/release/public-v3.0.0) branch. For a guide to building and running the SRW App v3.0.0, view the [SRW App v3.0.0 User's Guide](https://ufs-srweather-app.readthedocs.io/en/release-public-v3.0.0/). Visit the [NOAA EPIC website](https://epic.noaa.gov/ufs-short-range-weather-application-v3-0-0-release/) for more information about the release.

This repository contains the model code and external links needed to build the UFS Short-Range Weather (SRW) Application, which focuses on predictions of atmospheric behavior from less than an hour to about two days. The application includes a user-friendly workflow, with pre-processing (preparation of inputs), a forecast model, and post-processing. The forecast model used in this application is the [UFS Weather Model](https://github.com/ufs-community/ufs-weather-model/wiki).

This wiki includes a [Getting Started](https://github.com/ufs-community/ufs-srweather-app/wiki#getting-started) section below with recommendations for new users. It also includes [information for developers](https://github.com/ufs-community/ufs-srweather-app/wiki#information-for-code-developers-and-reviewers) on code management procedures and contributions to the SRW App. 

## Contact Us

- **Lead Code Manager:** Michael Lueken (michael.lueken@noaa.gov)
- **User Support:** Joshua Kublnick (post questions under [Discussions](https://github.com/ufs-community/ufs-srweather-app/discussions/categories/q-a) or email support.epic@noaa.gov)

## Getting Started

Before running the SRW App, users should determine which of the four [levels of support](https://github.com/ufs-community/ufs-srweather-app/wiki/Supported-Platforms-and-Compilers) is applicable to their system. Generally, Level 1 & 2 systems are restricted to those with access through NOAA and its affiliates. These systems are named (e.g., Ursa, Orion, Derecho). Level 3 & 4 systems include certain personal computers or non-NOAA-affiliated HPC systems. 

The [Quick Start Chapter](https://ufs-srweather-app.readthedocs.io/en/develop/UsersGuide/BuildingRunningTesting/Quickstart.html) provided in the [User's Guide](https://ufs-srweather-app.readthedocs.io/en/develop/) is an excellent place for new users to begin. It provides details on how to clone the SRW App, build it, and run a forecast. 

## Documentation and User Support
The SRW App User's Guide has the most comprehensive information on the SRW App, including links to more thorough technical documentation for its components. Users may need different versions of the User's Guide depending on their goals:

| Version | Description |
| :---    | :--- |
| [Develop Branch](https://ufs-srweather-app.readthedocs.io/en/develop) | Documentation for the head of the development branch. This may have gaps and errors. |
| [Release v3.0.0](https://ufs-srweather-app.readthedocs.io/en/release-public-v3.0.0/) | Documentation for the most recent release (v3.0.0). |
| [Release v2.2.0](https://ufs-srweather-app.readthedocs.io/en/release-public-v2.2.0/) | Documentation for the v2.2.0 rlease. |
| [Release v2.1.0](https://ufs-srweather-app.readthedocs.io/en/release-public-v2.1.0/) | Documentation for the v2.1.0 release. |
| [Release v2.0.0](https://ufs-srweather-app.readthedocs.io/en/release-public-v2/) | Documentation for the v2.0.0 release (no longer supported). |
| [Release v1.0.1](https://ufs-srweather-app.readthedocs.io/en/ufs-v1.0.1) | Documentation for the v1.0.1 release (no longer supported). |
| [Release v1.0.0](https://ufs-srweather-app.readthedocs.io/en/ufs-v1.0.0) | Documentation for the v1.0.0 release (no longer supported). |

Users can also get expert help through the UFS Community Forums.

<a href="https://github.com/ufs-community/ufs-srweather-app/discussions"><img width="700" alt="image_2004_srw_support_forum" src="https://user-images.githubusercontent.com/3519281/80047749-830b3a00-84cb-11ea-93f7-0d58d8e397c9.png"></a>

## Information for Code Developers and Reviewers

- The [SRW App Hierarchical Repository Structure](https://github.com/ufs-community/ufs-srweather-app/wiki/SRW-Hierarchical-Repository-Structure-and-Code-Contribution-Information) page provides information on the SRW App structure, its submodules, and points of contact for each. 
- The [Code Contributor's Guide](https://ufs-srweather-app.readthedocs.io/en/develop/ContribGuide/index.html) describes how to contribute and test code for the `ufs-srweather-app` repository. Among other topics, it includes: 
  - A chapter on [Working with Git Submodules](https://ufs-srweather-app.readthedocs.io/en/develop/ContribGuide/git-submodules.html) 
  - An [overview of the PR process](https://ufs-srweather-app.readthedocs.io/en/develop/ContribGuide/contributing.html#fork-and-pr-overview)
  - A [documentation chapter](https://ufs-srweather-app.readthedocs.io/en/latest/ContribGuide/documentation.html) that outlines processes and expectations regarding SRW App documentation.  
- The [Code Manager's Guide](https://github.com/ufs-community/ufs-srweather-app/wiki/Code-Manager's-Guide) provides information on how to review pull requests (PRs). 
- Developers wanting to move development from forks of the old `regional_workflow` repository can find information [on this page](https://github.com/ufs-community/ufs-srweather-app/wiki/Procedure-for-merging-branches-from-old-regional_workflow-repository-to-ufs-srweather-app#Procedure-for-user-forks).

## Releases
The latest public release of the SRW App is [v3.0.0](https://github.com/ufs-community/ufs-srweather-app/releases/tag/ufs-srw-v3.0.0). See the [releases](https://github.com/ufs-community/ufs-srweather-app/releases) page for more information on current and past releases.
