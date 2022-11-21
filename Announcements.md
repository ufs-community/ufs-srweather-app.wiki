## Announcements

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

The regional_workflow repository has been deprecated and its contents and history merged into this repository. The details of this process can be found in the [public announcement document](https://docs.google.com/document/d/17n4YD4T9ZL9IlkSQQf1cedcUbiL2THLIY_d2NG02ysQ/edit). Users with remaining work in their fork of the regional_workflow repository can reference [this page](https://github.com/ufs-community/ufs-srweather-app/wiki/Procedure-for-merging-branches-from-old-regional_workflow-repository-to-ufs-srweather-app) for instructions on migrating that work to the new, merged repository.

### Code Release: 23 June 2022

The UFS Community is proud to announce the public release (version 2.0.0) of the UFS Short-Range Weather Application. This newly updated weather application is designed for short range (up to two days) regional forecasts located anywhere on the globe. It contains the Common Community Physics Package (CCPP) v6.0.0, version 10.1.0 of the Unified Post Processor (UPP) and version 3.0.0 of the UFS Weather Model. Documentation has been significantly enhanced and numerous test cases with all associated data files are now available to the public. The application is highly portable and detailed instructions describe how to build and run on a wide variety of platforms, including Ubuntu Linux and MacOS. 


### Code Release: 4 March 2021

The UFS Short-Range Weather (SRW) Application v1.0.0 was publicly released on 3/4/2021. A news article is available at [https://www.weather.gov/news/210403-ufs](https://www.weather.gov/news/210403-ufs) and a full release description can be found at [https://ufscommunity.org/news/srwa](https://ufscommunity.org/news/srwa). This is the first major release of the application that targets predictions of atmospheric behavior on a limited spatial domain and on time scales from less than an hour out to several days. The UFS SRW App is the foundation for building NOAA’s future convection-allowing ensemble forecast system, known as the Rapid Refresh Forecast System (RRFS).

The first public release of the SRW App results from a collaboration between several cooperative institutes and universities, the Developmental Testbed Center (DTC), and the National Oceanic and Atmospheric Administration (NOAA). The release is available through the GitHub repository [https://github.com/ufs-community/ufs-srweather-app](https://github.com/ufs-community/ufs-srweather-app), with full documentation available at [https://ufs-srweather-app.readthedocs.io/en/ufs-v1.0.0](https://ufs-srweather-app.readthedocs.io/en/ufs-v1.0.0) and support available through the UFS forums [https://forums.ufscommunity.org/](https://forums.ufscommunity.org/).