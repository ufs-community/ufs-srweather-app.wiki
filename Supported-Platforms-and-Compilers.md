Four levels of support have been defined for the UFS Short Range Weather (SRW) App.  The four testing level definitions are:

* Level 1 (Pre-configured): Libraries built and available in central location, code builds, full testing of model
* Level 2 (Configurable): Libraries and code builds (but no central location for the libraries), full testing of model
* Level 3 (Limited test platforms): Libraries and code builds, limited testing of the model
* Level 4 (Build only platforms): Libraries and code build, no tests with running the model							

# Support Level 1:  Pre-Configured Platforms

Pre-configured platforms are platforms where all of the required libraries for building community releases of UFS models and applications are available in a central place. That means bundled libraries (NCEPLIBS) and third-party libraries (NCEP-external) have both been built. Applications and models are expected to build and run out of the box.

| Platform            | Compilers used          | System Documentation                                                |
|---------------------|-------------------------|---------------------------------------------------------------------|
| Cheyenne            | Intel-19.0.5, GNU-8.3.0 | https://www2.cisl.ucar.edu/resources/computational-systems/cheyenne |
| Hera                | Intel-18.0.5            | https://heradocs.rdhpcs.noaa.gov/wiki/index.php                     |
| Jet (k-jet)         | Intel-18.0.5            | https://jetdocs.rdhpcs.noaa.gov/wiki/index.php/Start                |
| Orion               | Intel-19.1.0            |                                                                     |
| WCOSS - Phase3/3/5  |                         |                                                                     |
| WCOSS - Cray        |                         |                                                                     |