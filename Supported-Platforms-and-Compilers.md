Four levels of support have been defined for the UFS Short Range Weather (SRW) App. The four testing level definitions are:

* Level 1 (Pre-configured): Libraries built and available in central location, code builds, full testing of model
* Level 2 (Configurable): Libraries and code builds (but no central location for the libraries), full testing of model
* Level 3 (Limited test platforms): Libraries and code builds, limited testing of the model
* Level 4 (Build only platforms): Libraries and code build, no tests with running the model							

## Support Level 1:  Pre-Configured Platforms

Pre-configured platforms are platforms where all of the required libraries for building community releases of UFS models and applications are available in a central place. That means bundled libraries (NCEPLIBS) and third-party libraries (NCEP-external) have both been built. Applications and models are expected to build and run out of the box. Users must have access to these systems in order to use them.

| Platform            | Compilers used          | NCEPLIBS(-external) installation | System Documentation                                                |
|---------------------|-------------------------|----------------------------------|-----------------------------------|
| Cheyenne            | Intel 19.1.1  | /glade/p/ral/jntp/GMTB/tools/NCEPLIBS-ufs-v2.0.0/intel-19.1.1/mpt-2.19 | https://www2.cisl.ucar.edu/resources/computational-systems/cheyenne |
| Cheyenne            | GNU 10.1.0     | /glade/p/ral/jntp/GMTB/tools/NCEPLIBS-ufs-v2.0.0/gnu-10.1.0/mpt-2.19    | https://www2.cisl.ucar.edu/resources/computational-systems/cheyenne |
| Hera                | Intel 18.0.5.274  | /scratch1/BMC/gmtb/software/NCEPLIBS-ufs-v2.0.0/intel-18.0.5.274/impi-2018.0.4 | https://heradocs.rdhpcs.noaa.gov/wiki/index.php                     |
| Jet (k-jet)         | Intel 18.0.5.274  | /lfs4/HFIP/hfv3gfs/software/NCEPLIBS-ufs-v2.0.0/intel-18.0.5.274/impi-2018.4.274 | https://jetdocs.rdhpcs.noaa.gov/wiki/index.php/Start                |
| Orion               | Intel 19.1.0.166  | /apps/contrib/NCEP/libs/NCEPLIBS-ufs-v2.0.0/intel-19.1.0.166/impi-2020.0.166          | https://oriondocs.rdhpcs.noaa.gov/wiki/index.php/Main_Page          |                                                       
| WCOSS - Phase3/3/5  | Intel 18.0.1.163 | /usrx/local/nceplibs/dev/NCEPLIBS/cmake/install/NCEPLIBS-ufs-v2.0.0/ips-18.0.1.163/impi-18.0.1                                                             | https://wcossdocs.ncep.noaa.gov/userwiki/index.php/Main_Page |
| WCOSS - Cray        | Intel 18.1.163 | /usrx/local/nceplibs/NCEPLIBS/cmake/install/NCEPLIBS-v1.3.0/modules    | https://wcossdocs.ncep.noaa.gov/userwiki/index.php/Main_Page                                     |
| Gaea        | Intel-19.0.5 |  /lustre/f2/pdata/esrl/gsd/ufs/NCEPLIBS-ufs-v2.0.0/intel-19.0.5.281/cray-mpich-7.7.11    |                                      |

## Support Level 2:  Configurable Platforms

Configurable platforms are platforms where all of the required libraries for building community releases of UFS models and applications are expected to install successfully, but are not available in a central place. Applications and models are expected to build and run once the required bundled libraries (NCEPLIBS) and third-party libraries (NCEPLIBS-external) are built. Users must have access to these systems in order to use them.

| Platform            | Compilers used          | System Documentation                                                |
|---------------------|-------------------------|---------------------------------------------------------------------|
| Stampede2           | Intel-18.0.2            | https://www.tacc.utexas.edu/systems/stampede2                       |
| Odin                | Intel-19.0.5            |                                                                     |

Special instructions are provided for Stampede2 at the following URL: https://github.com/ywangwof/ufs-srweather-app/wiki/Getting-Started-on-Stampede.

## Support Level 3:  Limited Test Platforms

On limited-test platforms, the required libraries build and the model builds, but only limited testing has been done with running the model.
 
| Platform                          | Compilers used                        |
|-----------------------------------|---------------------------------------|
| MacOS Mojave 10.14.6	            | GNU-9.2.0                             |
| MacOS Mojave 10.14.6	            | clang-9.0.0 + gfortran-9.2.0          |
| MacOS Catalina 10.15.7            | clang-10.0.0 + gfortran 10.2.0        |
| MacOS Catalina 10.15.7            | GNU-9.3.0                             |
| MacOS Catalina 10.15.7            | GNU-10.2.0                            |
| Redhat Linux 8.2                  | GNU 9.2.1                             |
| Ubuntu Linux 20.04 LTS            | GNU 9.3.0                             |
| Ubuntu Linux 18.04 LTS (Docker)   | GNU 9.3.0                             |

**Amazon Machine Images (AMIs)** to use on the Amazon Web Services (AWS) Cloud are available for: 
* Redhat Linux 8.2 (AMI Name/ID: ufs-srw-v1.0.0-redhat-8/ami-0a5dba7418caaf83b) 
* Ubuntu Linux 20.04 LTS (AMI Name/ID: ufs-srw-v1.0.0-ubuntu-20/ami-0d9b145c960ba83bb) 

These AMIs have been installed following the instructions in https://github.com/NOAA-EMC/NCEPLIBS-external/blob/ufs-v2.0.0/doc/README_redhat_gnu.txt and https://github.com/NOAA-EMC/NCEPLIBS-external/blob/ufs-v2.0.0/doc/README_ubuntu_gnu.txt, i.e. the user does not have to install the prerequisite libraries (NCEPLIBS-external, NCEPLIBS) or the Python environment to run the workflow or generate the graphics. The AMIs are single-node configurations which allow the user to run experiments based on the instance type (in particular the available memory) chosen at launch time.

For **macOS** users, example setup instructions are available here: https://github.com/NOAA-EMC/NCEPLIBS-external/blob/ufs-v2.0.0/doc/README_macos_gccgfortran.txt (GNU gcc+gfortran), https://github.com/NOAA-EMC/NCEPLIBS-external/blob/ufs-v2.0.0/doc/README_macos_clanggfortran.txt (LLVM clang + GNU gfortran).

Detailed instructions on how to use the **Docker** container are provided in https://github.com/NOAA-EMC/NCEPLIBS-external/blob/ufs-v2.0.0/doc/README_docker_gnu.md.

## Support Level 4:  Build Only Platforms

On build-only platforms, the required libraries and model build, but there has been no further testing.
| Platform                  | Compilers used                        |
|---------------------------|---------------------------------------|
|                           |                                       |

