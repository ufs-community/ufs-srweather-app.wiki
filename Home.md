# Welcome to the UFS Short-Range Weather Application wiki!

### For a guide to building and running the Short-Range Weather (SRW) Application, [see the SRW App User's Guide](https://ufs-srweather-app.readthedocs.io/en/develop).

This repository contains the model code and external links needed to build the UFS Short-Range Weather Application, which focuses on predictions of atmospheric behavior from less than an hour to about two days. The application includes a user-friendly workflow, with pre-processing (preparation of inputs), a forecast model, and post-processing. The forecast model used in this application is the UFS Weather Model: https://github.com/ufs-community/ufs-weather-model/wiki

This wiki includes a Getting Started section below with recommendations for new users. It also includes information for developers on code management procedures and contributions to the SRW App. 

## Getting Started

Before running the Short-Range Weather (SRW) Application, users should determine which of the four [levels of support](https://github.com/ufs-community/ufs-srweather-app/wiki/Supported-Platforms-and-Compilers) is applicable to their system. Generally, Level 1 & 2 systems are restricted to those with access through NOAA and its affiliates. These systems are named (e.g., Hera, Orion, Cheyenne). Levels 3 & 4 include certain personal computers or non-NOAA-affiliated HPC systems. 

The Quick Start Chapter provided in the [User's Guide](https://ufs-srweather-app.readthedocs.io/en/develop/) is an excellent place for new users to begin. It provides details on how to clone the SRW App, build it, and run a forecast. Users can access the documentation for the SRW App version that they plan to run by clicking on the caret symbol next to the branch name in the bottom lefthand corner.

## Documentation and User Support
The UFS Short-Range Weather Application User's Guide has the most comprehensive information on the SRW App, including links to more thorough technical instructions.

Users may need different versions of the User's Guide depending on their goals:

| Version | Description |
| :---    | :--- |
| [Develop Branch/Latest](https://ufs-srweather-app.readthedocs.io/en/develop) | Documentation for the head of the development branch. This may have gaps and errors. |
| [Release v2.0.0](https://ufs-srweather-app.readthedocs.io/en/release-public-v2/) | Documentation for the most recent release (v2.0.0). |
| [Release v1.0.1](https://ufs-srweather-app.readthedocs.io/en/ufs-v1.0.1) | Documentation for the v1.0.1 release. |
| [Release v1.0.0](https://ufs-srweather-app.readthedocs.io/en/ufs-v1.0.0) | Documentation for the v1.0.0 release. |

Users can also get expert help through a community forum.

<a href="https://forums.ufscommunity.org/forum/short-range-weatherconvection-allowing-application"><img width="700" alt="image_2004_srw_support_forum" src="https://user-images.githubusercontent.com/3519281/80047749-830b3a00-84cb-11ea-93f7-0d58d8e397c9.png"></a>

## Information for Code Developers and Reviewers

A description of how to contribute, test and review code for the regional_workflow repository can be found [here](https://ufs-srweather-app.readthedocs.io/en/develop/ContributorsGuide.html). (Ctrl-click to open in a new tab or window.)

