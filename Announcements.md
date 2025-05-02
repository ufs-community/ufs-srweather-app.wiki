## Announcements

## Code Release: 9 April 2025

The Earth Prediction Innovation Center (EPIC) and the Unified Forecast System (UFS) community are proud to announce the public release of the Short-Range Weather (SRW) Application (App) v3.0.0. This release is an update to the v2.2.0 release from October 2023 and reflects a number of changes currently available in the SRW App develop branch. The Application is designed for short-range (up to two days) regional forecasts located anywhere on the globe. The new release includes the following updates:
- Integration of Community Fire Behavior Model, developed by the CFBM group at NSF-NCAR: 
  - Enabled fire simulation on a very high-resolution fire modeling grid nested within the atmospheric domain
  - Updated documentation and workflow end-to-end (WE2E) test to reflect the two-way coupling feature
- Integration of Smoke and Dust (SD) Capabilities to the SRW App develop branch
  - Added a new SD WE2E test, a sample configuration YAML file (config.smoke_dust.yaml), and a separate Conda environment (sd_environment.yml)
  - Added the FV3_HRRR_gf physics suite for SD capabilities
  - Ported SD features to all Tier-1 platforms
  - Completed various SD-related script updates and bug fixes
  - Integration of verification options for smoke and dust forecast fields
- Miscellaneous enhancements, including: 
  - Physical parameterizations: UFS Weather Model updated with the latest developments in physical parameterizations. Includes the RRFS_sas physics suite for the Rapid Refresh Forecast System (RRFS) v1. RRFS v1 is a high-resolution limited-area NOAA developmental model being proposed for operational implementation at the National Weather Service.
  - Newly added/supported grids: The SUBCONUS_CO_3km (3km grid over Colorado) and SUBCONUS_CO_1km (1km grid over Colorado) predefined grids were created for UFS FIRE but can be used by any experiments
  - Verification (VX): Simplified verification tasks, improved METplus configuration, and added the MET_ensemble_verification_winter_wx test
  - Workflow: Added option to install Miniforge for SRW environments (srw_app, srw_graphics, srw_aqm); replaced Unified Workflow (UW) CLI with API calls in Python scripts.
  - Data: Reorganized S3 data bucket structure for better versioning and data management
  - Graphics: Improved plotting for better visibility and ensemble outputs
  - Testing & CI/CD: Improved Jenkinsfile handling, skill-score metrics, and platform node skipping; added remaining [UFS case studies](https://github.com/ufs-community/ufs-srweather-app/tree/develop/tests/WE2E/test_configs/ufs_case_studies) as WE2E tests.
  - Dependencies: Upgraded SRW App to spack-stack 1.6.0 
  - Updated UFS Weather Model and component hashes
  - Miscellaneous bug fixes since the SRW App v2.2.0 release, including issues related to verification, CI/CD, cloud instances, and dependencies.
- Documentation updates and enhancements:
  - Documentation for fire and SD capabilities
  - Addition of [technical documentation](https://ufs-srweather-app.readthedocs.io/en/release-public-v3.0.0/TechDocs/index.html) and documentation testing via GitHub Actions
  - New tutorials:
    - [Halloween Storm with METplus verification](https://github.com/ufs-community/ufs-srweather-app/blob/develop/doc/UsersGuide/BuildingRunningTesting/tutorials/tutorial4.inc)
    - [Gulf Coast Blizzard with public data and user-defined grid](https://github.com/ufs-community/ufs-srweather-app/blob/develop/doc/UsersGuide/BuildingRunningTesting/tutorials/tutorial6.inc)
- Updated [container for the v3.0.0 release](https://noaa-ufs-srw-pds.s3.amazonaws.com/experiment-user-cases/release-public-v3.0.0/ubuntu22.04-intel-srw-release-public-v3.0.0.img)

The [v3.0.0 User's Guide](https://ufs-srweather-app.readthedocs.io/en/release-public-v3.0.0/) has been updated to reflect these improvements to the Application, and numerous test cases with all associated data files are also available to the public in the [SRW App data bucket](https://registry.opendata.aws/noaa-ufs-shortrangeweather/)). Interested users can get support by submitting a question through the [GitHub Discussions Q & A page](https://github.com/ufs-community/ufs-srweather-app/discussions/categories/q-a).

### Code Release: 31 October 2023

The Earth Prediction Innovation Center (EPIC) and the Unified Forecast System (UFS) community are proud to announce the public release of the Short-Range Weather Application (SRW App) version 2.2.0. This release is an update to the version 2.1.0 release from November 2022 and reflects a number of changes currently available in the SRW App develop branch. The Application is designed for short-range (up to two days) regional forecasts located anywhere on the globe. The new release includes the following updates:

* Bug fixes since the v2.1.0 release
* Addition of the supported FV3_RAP physics suite (PR [#811](https://github.com/ufs-community/ufs-srweather-app/pull/811)) and support for the RRFS_NA_13km predefined grid
* Addition of FV3_GFS_v17_p8 physics suite (PR [#574](https://github.com/ufs-community/ufs-srweather-app/pull/574))
* Updates to [CCPP](https://ufs-srweather-app.readthedocs.io/en/release-public-v2.2.0/Reference/Glossary.html#term-CCPP) that target the top of the main branch (which is ahead of CCPP v6.0.0). View a [detailed summary of CCPP updates](https://ufs-srweather-app.readthedocs.io/en/release-public-v2.2.0/BackgroundInfo/CCPPUpdates.html#ccppupdates) that came in ahead of the SRW App v2.2.0 release.
* Expansion of [Level 1 platforms](https://github.com/ufs-community/ufs-srweather-app/wiki/Supported-Platforms-and-Compilers) to include Derecho, Hercules, and Gaea C5 (PRs [#894](https://github.com/ufs-community/ufs-srweather-app/pull/894), [#898](https://github.com/ufs-community/ufs-srweather-app/pull/898), [#911](https://github.com/ufs-community/ufs-srweather-app/pull/911))
* Transition to spack-stack modulefiles for most supported platforms to align with the UFS WM shift to spack-stack (PRs [#913](https://github.com/ufs-community/ufs-srweather-app/pull/913) and [#941](https://github.com/ufs-community/ufs-srweather-app/pull/941))
* Overhaul of WE2E testing suite (see, e.g., PRs [#686](https://github.com/ufs-community/ufs-srweather-app/pull/686), [#732](https://github.com/ufs-community/ufs-srweather-app/pull/732), [#864](https://github.com/ufs-community/ufs-srweather-app/pull/864), [#871](https://github.com/ufs-community/ufs-srweather-app/pull/871))
* Improvements to the CI/CD automated testing pipeline (see, e.g., PRs [#707](https://github.com/ufs-community/ufs-srweather-app/pull/707) and [#847](https://github.com/ufs-community/ufs-srweather-app/pull/847))
* Incorporation of additional METplus verification capabilities (PRs [#552](https://github.com/ufs-community/ufs-srweather-app/pull/552), [#614](https://github.com/ufs-community/ufs-srweather-app/pull/614), [#757](https://github.com/ufs-community/ufs-srweather-app/pull/757), [#853](https://github.com/ufs-community/ufs-srweather-app/pull/853))
* Integration of the Unified Workflow’s templater tool (PR [#793](https://github.com/ufs-community/ufs-srweather-app/pull/793))
* Ability to create a user-defined custom workflow (PR [#676]((https://github.com/ufs-community/ufs-srweather-app/pull/676))
* Option to use a custom vertical coordinate file with different distribution of vertical layers (PR [#813](https://github.com/ufs-community/ufs-srweather-app/pull/813)) and [documentation on how to use this feature](https://ufs-srweather-app.readthedocs.io/en/release-public-v2.2.0/CustomizingTheWorkflow/LAMGrids.html#changing-the-number-of-vertical-levels) (PR [#888](https://github.com/ufs-community/ufs-srweather-app/pull/888))
* Incorporation of plotting tasks into the workflow (PR [#482](https://github.com/ufs-community/ufs-srweather-app/pull/482)); addition of ability to plot on both CONUS and smaller regional grid (PR [#560](https://github.com/ufs-community/ufs-srweather-app/pull/560))
* Addition of a sample verification case (PR [#500]((https://github.com/ufs-community/ufs-srweather-app/pull/500)) with [documentation](https://ufs-srweather-app.readthedocs.io/en/release-public-v2.2.0/BuildingRunningTesting/VXCases.html)
* A new [tutorial chapter](https://ufs-srweather-app.readthedocs.io/en/release-public-v2.2.0/BuildingRunningTesting/Tutorial.html) in the documentation (PR [#584](https://github.com/ufs-community/ufs-srweather-app/pull/584))
* Incorporation of [UFS Case Studies](https://github.com/dtcenter/ufs-case-studies) within the WE2E framework (PRs [#736](https://github.com/ufs-community/ufs-srweather-app/pull/736) and [#822](https://github.com/ufs-community/ufs-srweather-app/pull/822))
* Air Quality Modeling (AQM) capabilities (unsupported but available; see PR [#613](https://github.com/ufs-community/ufs-srweather-app/pull/613))
* Miscellaneous documentation updates to reflect the changes above

The [v2.2.0 User's Guide](https://ufs-srweather-app.readthedocs.io/en/release-public-v2.2.0/) has been updated to reflect these improvements to the Application, and numerous test cases with all associated data files are also available to the public in the [SRW App data bucket](https://registry.opendata.aws/noaa-ufs-shortrangeweather/)). Interested users can get support by submitting a question through the [GitHub Discussions Q & A page](https://github.com/ufs-community/ufs-srweather-app/discussions/categories/q-a).

### Code Release: 17 November 2022

The Earth Prediction Innovation Center (EPIC) and the Unified Forecast System (UFS) community are proud to announce the public release of the UFS Short-Range Weather (UFS SRW) Application version 2.1.0. This release is an update to the version 2.0.0 release from June 2022 and reflects a number of changes currently available at the head of the UFS SRW development branch. The Application is designed for short-range (up to two days) regional forecasts located anywhere on the globe. The new release includes the following updates:

   * Conversion to a Python workflow (from the former shell workflow)
   * Improved container support, including the option to run across compute nodes using Rocoto
   * Updates to physical parameterizations within the Common Community Physics Package (CCPP) (see detailed description [here](https://ufs-srweather-app.readthedocs.io/en/release-public-v2.1.0/tables/CCPPUpdates.html#ccppupdates))
   * Support for the Unified Post Processor (UPP) to be run inline
   * Addition of a multi-purpose code clean-up script (devclean.sh)
   * Improved support for the METplus verification suite

The User's Guide, available [here](https://ufs-srweather-app.readthedocs.io/en/release-public-v2.1.0/), has been updated to reflect these improvements to the Application, and numerous test cases with all associated data files are also available to the public [here](https://ufs-srweather-app.readthedocs.io/en/release-public-v2.1.0/InputOutputFiles.html). Interested users can get support by submitting a question through the [GitHub Discussions](https://github.com/ufs-community/ufs-srweather-app/discussions).

### Repository change: 8 September 2022

The `regional_workflow` repository has been deprecated and its contents and history merged into this repository. The details of this process can be found in the [public announcement document](https://docs.google.com/document/d/17n4YD4T9ZL9IlkSQQf1cedcUbiL2THLIY_d2NG02ysQ/edit). Users with remaining work in their fork of the `regional_workflow` repository can reference [this page](https://github.com/ufs-community/ufs-srweather-app/wiki/Procedure-for-merging-branches-from-old-regional_workflow-repository-to-ufs-srweather-app) for instructions on migrating that work to the new, merged repository.

### Code Release: 23 June 2022

The UFS Community is proud to announce the public release (version 2.0.0) of the UFS Short-Range Weather Application. This newly updated weather application is designed for short range (up to two days) regional forecasts located anywhere on the globe. It contains the Common Community Physics Package (CCPP) v6.0.0, version 10.1.0 of the Unified Post Processor (UPP) and version 3.0.0 of the UFS Weather Model. Documentation has been significantly enhanced and numerous test cases with all associated data files are now available to the public. The application is highly portable and detailed instructions describe how to build and run on a wide variety of platforms, including Ubuntu Linux and MacOS. 


### Code Release: 4 March 2021

The UFS Short-Range Weather (SRW) Application v1.0.0 was publicly released on 3/4/2021. A news article is available at [https://www.weather.gov/news/210403-ufs](https://www.weather.gov/news/210403-ufs) and a full release description can be found at [https://ufscommunity.org/news/srwa](https://ufscommunity.org/news/srwa). This is the first major release of the application that targets predictions of atmospheric behavior on a limited spatial domain and on time scales from less than an hour out to several days. The UFS SRW App is the foundation for building NOAA’s future convection-allowing ensemble forecast system, known as the Rapid Refresh Forecast System (RRFS).

The first public release of the SRW App results from a collaboration between several cooperative institutes and universities, the Developmental Testbed Center (DTC), and the National Oceanic and Atmospheric Administration (NOAA). The release is available through the GitHub repository [https://github.com/ufs-community/ufs-srweather-app](https://github.com/ufs-community/ufs-srweather-app), with full documentation available at [https://ufs-srweather-app.readthedocs.io/en/ufs-v1.0.0](https://ufs-srweather-app.readthedocs.io/en/ufs-v1.0.0) and support available through the UFS forums [https://forums.ufscommunity.org/](https://forums.ufscommunity.org/).