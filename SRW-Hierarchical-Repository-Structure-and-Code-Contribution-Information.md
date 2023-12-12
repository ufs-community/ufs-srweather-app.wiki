## Hierarchical Repository Structure of the Short-Range Weather App and Its Submodules
This map of the Unified Forecast System (UFS) Short-Range Weather (SRW) Application (App) and its submodules is up to date as of 10/05/2023; it is recommended that developers using the SRW App check the `Externals.cfg` file or the `.gitmodule` file in the root directory for the most recent submodules and their current hashes/branches. 

<img src='OtherImages/SRW-Hierarchical-Repo-Structure.png' width='75%'>

## Code Contribution Information
### `ufs-srweather-app` and submodules
#### [ufs-srweather-app](https://github.com/ufs-community/ufs-srweather-app)
This repository contains model code and external links needed to build the UFS SRW Application, which focuses on predictions of atmospheric behavior from less than an hour to about two days.
- **Submodules:** [ufs-weather-model](https://github.com/ufs-community/ufs-weather-model), [ufs_utils](https://github.com/ufs-community/UFS_UTILS), [UPP](https://github.com/NOAA-EMC/UPP), [NEXUS](https://github.com/noaa-oar-arl/NEXUS), [aqm-utils](https://github.com/NOAA-EMC/AQM-utils), [workflow-tools](https://github.com/ufs-community/workflow-tools) 
- **Code Contribution:** `ufs-srweather-app` follows the Gitflow development process.  The Code Contributor’s Guide contains detailed information on forking the repository, opening an issue, and submitting a pull request for contributing to the `ufs-srweather-app` repository.
- **Point of Contact**
  For general questions or troubleshooting help, please open a [GitHub Discussion](https://github.com/ufs-community/ufs-srweather-app/discussions/categories/q-a). To report a verifiable bug in the code, file a [GitHub Issue](https://github.com/ufs-community/ufs-srweather-app/issues/new/choose). Code Manager: Michael Lueken (michael.lueken@noaa.gov)

#### [ufs-weather-model](https://github.com/ufs-community/ufs-weather-model)
The `ufs-weather-model` repository contains the model code and external links needed to build the UFS atmospheric model and associated components.

- **Parent:** [ufs-srweather-app](https://github.com/ufs-community/ufs-srweather-app)
- **Submodules:** [AQM](https://github.com/NOAA-EMC/AQM), [CDEPS](https://github.com/NOAA-EMC/CDEPS), [CICE](https://github.com/NOAA-EMC/CICE), [CMakeModules](https://github.com/NOAA-EMC/CMakeModules), [CMEPS](https://github.com/NOAA-EMC/CMEPS), [FV3ATM](https://github.com/NOAA-EMC/fv3atm), [GOCART](https://github.com/GEOS-ESM/GOCART), [HYCOM](https://github.com/NOAA-EMC/HYCOM-src), [MOM6](https://github.com/NOAA-EMC/MOM6), [NOAHMP](https://github.com/NOAA-EMC/noahmp), [WW3](https://github.com/NOAA-EMC/WW3), [stochastic_physics](#stochastic_physics), 
- **Code Contribution:** Information on the commit queue and checking out the latest code can be found on the [UFS Weather Model wiki](https://github.com/ufs-community/ufs-weather-model/wiki#developer-information).
- **Point of Contact:** For general questions or troubleshooting help, please open a [GitHub Discussion](https://github.com/ufs-community/ufs-weather-model/discussions/categories/q-a). To report a verifiable bug in the code, file a [GitHub Issue](https://github.com/ufs-community/ufs-weather-model/issues/new/choose). Code Manager: Jong Kim (jong.kim@noaa.gov)

#### [ufs_utils](https://github.com/ufs-community/UFS_UTILS)
`UFS_UTILS` contains preprocessing utilities for the UFS. 
- **Parent:** [ufs-srweather-app](#ufs-srweather-app)
- **Submodules:** [ccpp-physics@3a306a4](#ccpp-physics)
- **Code Contribution:** `ufs_utils` follows the Gitflow development process. The [UFS-UTILS wiki](https://github.com/ufs-community/UFS_UTILS/wiki/3.-Checking-out-code-and-making-changes) provides detailed information on forking the repository, opening an issue, and submitting a pull request for contributing to the `ufs_utils` repository.
- **Point of Contact:** For general questions or debugging help, please open a [GitHub Issue](https://github.com/ufs-community/UFS_UTILS/issues). Code managers: George Gayno (george.gayno@noaa.gov); Jeff Beck (jeff.beck@noaa.gov); Larissa Reames (larissa.reames@noaa.gov)

#### [UPP](https://github.com/NOAA-EMC/UPP)
The Unified Post Processor is a software package designed to generate useful products from raw model output.

- **Parent:** [ufs-srweather-app](#ufs-srweather-app), [FV3ATM](https://github.com/NOAA-EMC/fv3atm)
- **Code Contribution:** The [UPP Code Development Guidelines](https://github.com/NOAA-EMC/UPP/wiki/UPP-Code-Development) contain detailed information on forking the repository, opening an issue, and submitting a pull request for contributing to the UPP repository.
- **Point of Contact:** Visit the current [list of code managers](https://github.com/NOAA-EMC/UPP/wiki/UPP-Code-Development) on the UPP wiki.

#### [NEXUS](https://github.com/noaa-oar-arl/NEXUS)
The NOAA Emission and eXchange Unified System (NEXUS) is an emissions processing system developed at the NOAA Air Resources Laboratory (ARL) for use with regional and global UFS atmospheric composition models.

- **Parent:**[ufs-srweather-app](https://github.com/ufs-community/ufs-srweather-app)
- **Submodules:** [HEMCO@9beb248](https://github.com/geoschem/HEMCO/tree/9beb248880270985d4fc3df6d954ccf0df56d932)
- **Code Contribution:** Issues can be opened [here](https://github.com/noaa-oar-arl/NEXUS/issues).
- **Point of Contact:** Raffaele Montuoro: raffaele.montuoro@noaa.gov; Barry Baker (barry.baker@noaa.gov)

#### [aqm-utils](https://github.com/NOAA-EMC/AQM-utils)
AQM Utilities (AQM-utils) includes the utility executables and python scripts to run SRW-AQM (Online-CMAQ).

**Parent:** [ufs-srweather-app](https://github.com/ufs-community/ufs-srweather-app)

**Code Contribution:** Issues can be opened [here](https://github.com/NOAA-EMC/AQM-utils/issues).

**Point of Contact:** Chan-Hoo Jeon (chan-hoo.jeon@noaa.gov)

#### [workflow-tools](https://github.com/ufs-community/workflow-tools)
Unified Workflow tools for use with UFS applications and beyond

**Parent:** [ufs-srweather-app](#ufs-srweather-app)

**Code Contribution:** The [Unifed Workflow Contributor’s Guide](https://unified-workflow.readthedocs.io/en/latest/Contributors_Guide/index.html) contains detailed information on forking the repository, opening an issue, creating a feature branch, and submitting a pull request to contribute to the `workflow-tools` repository.

**Point of Contact**
Christina Holt: christina.holt@noaa.gov

### `ufs-weather-model` submodules
#### [FV3ATM](https://github.com/NOAA-EMC/fv3atm)
Contains a driver and key subcomponents of the atmospheric component of NOAA’s UFS Weather Model

**Parent:** [ufs-weather-model](#ufs-weather-model)

**Submodules:** [ccpp-physics](#ccpp-physics)

**Code Contribution:** Issues can be opened [here](https://github.com/NOAA-EMC/fv3atm/issues).

#### [WW3](https://github.com/NOAA-EMC/WW3)
WAVEWATCH III is a community wave modeling framework that includes the latest scientific advancements in the field of wind-wave modeling and dynamics

**Parent:** [ufs-weather-model](#ufs-weather-model)

**Code Contribution:** WW3 follows the [Gitflow](https://github.com/NOAA-EMC/WW3/wiki/WW3-Gitflow) process. The WW3 [Developer Guide](https://github.com/NOAA-EMC/WW3/wiki/Developer-Guide) contains detailed information on forking the repository, opening an issue, and submitting a pull request for contributing to the WW3 repository.

#### [stochastic_physics](https://github.com/NOAA-PSL/stochastic_physics)
Contains the stochastic physics pattern generator for the UFS developed at NOAA/ESRL/PSL

**Parent:** [ufs-weather-model](#ufs-weather-model)

**Code Contribution:** Issues can be opened [here](https://github.com/NOAA-PSL/stochastic_physics/issues).

#### [CMakeModules](https://github.com/NOAA-EMC/CMakeModules)
Common CMake modulefiles used by Spack and CMake to find dependencies

**Parent:** [ufs-weather-model](#ufs-weather-model)

**Code Contribution:** Issues can be opened [here](https://github.com/NOAA-EMC/CMakeModules/issues).

#### [CMEPS](https://github.com/NOAA-EMC/CMEPS)
Community Mediator for Earth Prediction Systems is a [mediator](https://ufs-weather-model.readthedocs.io/en/latest/Glossary.html#term-Mediator) component for coupling Earth system model components.

**Parent:** [ufs-weather-model](#ufs-weather-model)

**Code Contribution:** Issues can be opened [here](https://github.com/NOAA-EMC/CMEPS/issues).

#### [HYCOM](https://github.com/NOAA-EMC/HYCOM-src)
Hybrid Coordinate Ocean Model source code

**Parent:** [ufs-weather-model](#ufs-weather-model)

**Code Contribution:** This repository is forked from the [authoritative HYCOM-src repository](https://github.com/HYCOM/HYCOM-src). Issues for the authoritative repository can be opened [here](https://github.com/HYCOM/HYCOM-src/issues).

#### [MOM6](https://github.com/NOAA-EMC/MOM6)
Modular Ocean Model source code

**Parent:** [ufs-weather-model](#ufs-weather-model)

**Code Contribution:** This repository is forked from the NOAA/GFDL [MOM6 repository](https://github.com/noaa-gfdl/mom6). The [MOM6 wiki](https://github.com/NOAA-GFDL/MOM6/wiki/Developer-workflow) provides detailed information on contributing code to the NOAA/GFDL repository.

#### [CICE](https://github.com/NOAA-EMC/CICE)
This repository contains the files and code needed to run the CICE sea ice numerical model starting with version 6. CICE is maintained by the CICE Consortium.

**Parent:** [ufs-weather-model](#ufs-weather-model)

**Code Contribution:** This is a fork of the [authoritative CICE repository](https://github.com/CICE-Consortium/CICE). Information on contributing to the authoritative repository can be found [here](https://github.com/CICE-Consortium/About-Us/wiki/Contributing).

#### [CDEPS](https://github.com/NOAA-EMC/CDEPS)
Community Data Models for Earth Prediction Systems

**Parent:** [ufs-weather-model](#ufs-weather-model)

**Code Contribution:** This repository is forked from the [authoritative CDEPS repository](https://github.com/ESCOMP/CDEPS). Issues for the authoritative repository can be opened [here](https://github.com/ESCOMP/CDEPS/issues).

#### [GOCART](https://github.com/GEOS-ESM/GOCART)
The Goddard Chemistry Aerosol Radiation and Transport model, including process library and framework interfaces

**Parent:** [ufs-weather-model](#ufs-weather-model)

**Code Contribution:** Information on licensing and contributing to GOCART can be found [here](https://github.com/GEOS-ESM/GOCART/blob/main/CONTRIBUTING.md).

#### [AQM](https://github.com/NOAA-EMC/AQM)
**Parent:** [ufs-weather-model](#ufs-weather-model)

**Code Contribution:** Issues can be opened [here](https://github.com/NOAA-EMC/AQM/issues).

#### [NOAHMP](https://github.com/NOAA-EMC/noahmp)
Official Noah-MP land surface model code 

**Parent:** [ufs-weather-model](#ufs-weather-model)

**Code Contribution:** The repository’s [README.md](https://github.com/NOAA-EMC/noahmp#readme) contains information on creating a fork, branching, and creating a pull request to contribute code to the NOAH-MP repository.

### FV3ATM Submodules
#### [ccpp-physics](https://github.com/ufs-community/ccpp-physics)
The Common Community Physics Package is designed to facilitate the implementation of physics innovations in state-of-the-art atmospheric models.

**Parent:** [ufs_utilsl](#ufs_utils), [FV3ATM](#FV3ATM)

**Code Contribution:** This repository is a ufs-community institutional fork of the [authoritative repository](https://github.com/NCAR/ccpp-physics). The [ccpp-physics wiki](https://github.com/ufs-community/ccpp-physics/wiki) provides information on opening an issue, branching, and regression testing to contribute to the institutional fork.

**Points Of Contact**
Grant Firl, [grant.firl@noaa.gov](mailto:grant.firl@noaa.gov)
Qingfu Liu, qingfu.liu@noaa.gov
Dustin Swales, [dustin.swales@noaa.gov](mailto:dustin.swales@noaa.gov)
Man Zhang, man.zhang@noaa.gov
### [atmos_cubed_sphere](https://github.com/NOAA-GFDL/GFDL_atmos_cubed_sphere)
Code for the 202305 release of the Finite Volume Cubed-Sphere Dynamical Core (FV3) from GFDL

**Parent:** [FV3ATM](#FV3ATM)

**Code Contribution:** Issues can be opened [here](https://github.com/NOAA-GFDL/GFDL_atmos_cubed_sphere/issues).

#### [ccpp-framework](https://github.com/NCAR/ccpp-framework)
This repository contains the Common Community Physics Package (CCPP) Framework, which is the infrastructure that connects CCPP physics schemes with a host model, as well as stand-alone tools for use with CCPP.

**Parent:** [FV3ATM](#FV3ATM)

**Code Contribution:** The [ccpp-framework wiki](https://github.com/NCAR/ccpp-framework/wiki/How-to-ask-a-question,-report-a-bug,-or-ask-for-a-new-feature) provides information on reporting a bug and requesting a feature.

**Point Of Contact**
Mike Kavulich, kavulich@ucar.edu
### Other Submodules

#### [HEMCO](https://github.com/geoschem/HEMCO)
The Harmonized Emissions Component source code is a software component for computing atmospheric emissions from different sources, regions, and species on a user-defined grid.

**Parent:** [NEXUS](#NEXUS)

**Code Contribution:** Issues can be opened [here](https://github.com/geoschem/HEMCO/issues).  

#### [rte-rrtmgp](https://github.com/earth-system-radiation/rte-rrtmgp)
Repository for RTE (Radiative transfer for Energetics) + RRTMGP (Rapid and accurate Radiative Transfer Model for General circulation model applications - Parallel), a set of code for computing radiative fluxes in planetary atmospheres

**Parent:** [ccpp-physics](#ccpp-physics)

**Code Contribution:** Issues can be opened [here](https://github.com/earth-system-radiation/rte-rrtmgp/issues).

#### [CMAQ](https://github.com/USEPA/CMAQ)
CMAQ is an active open-source development project of the U.S. EPA's Office of Research and Development that consists of a suite of programs for conducting air quality model simulations. CMAQ is supported by the CMAS Center: http://www.cmascenter.org/

**Parent:** [AQM](#AQM)

**Code Contribution:** Issues can be opened [here](https://github.com/USEPA/CMAQ/issues).
### [Icepack](https://github.com/CICE-Consortium/Icepack)
Development repository for sea-ice column physics

**Parent:** [CICE](#CICE)

**Code Contribution:** Detailed information on forking, workflows, and testing for contribution to Icepack can be found [here](https://github.com/CICE-Consortium/About-Us/wiki/Contributing).