## Date TBD: Short-Range Weather (SRW) Application 1.0 

**Tag** ufs-v1.0.0

**Release Notes**

[A release description is provided here.](https://ufscommunity.org/news/srwa/)

**Known Bugs**

* Input source string
  * The model code incorrectly ignores certain pre-processing fields available in the gfs_data.nc file unless the input source string written out by chgres_cube is set to be an FV3GFS Gaussian nemsio file.
  * Temporary fix:
    * For the release branch of UFS_UTILS, this source string is manually set to “FV3GFS GAUSSIAN NEMSIO FILE” regardless of input source (while unsatisfactory, this fix was deemed to be the best option to resolve this issue for the release).

* Radiation wrapper
  * A CCPP-physics submodule issue ([#565](https://github.com/NCAR/ccpp-physics/issues/565))
  * A unit conversion bug associated with the calculation of density impacts subsequent calculations of effective radius in Thompson MP that is used in RRTMG, impacting shortwave radiative fluxes.
  * A bug fix has been tested in gfsv16_ccpp global experiments and RRFS experiments. The results show significant impacts on the SW radiative fluxes and subsequently temperature when Thompson MP is used.

* Script to generate workflow (generate_FV3LAM_wflow.sh)
  * The ability of this script to catch errors is limited. If errors go unnoticed, it is possible that subsequent tasks (e.g. make_grid) fail.
    * Example: if the make_grid step fails with an error like
>         arcx, arcy   0.0000  0.0000
>         In bestesg_geo; a nonpositive domain parameter, garcx or garcy
>         STOP Failure flag returned from get_bestesg
      Inspect generate_FV3LAM_wflow.log for errors such as
>         .../constants.sh: line 8: bc: command not found

**Limitations / Disclaimers**

* The SRW application release at this time only supports horizontal grid resolutions of 3 and 12 km. Users wishing attempting to use finer grid resolutions ( < 3km ) should be aware that the topographic files will not support grid resolutions less than 3 km.  This limitation will hopefully be addressed in an upcoming release.

* 
