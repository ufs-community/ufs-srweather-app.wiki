## Date TBD: Short-Range Weather (SRW) Application 1.0 

**Tag** ufs-v1.0.0

**Release Notes**

[A release description is provided here.](https://ufscommunity.org/news/srwa/)

**Known Bugs**

* Radiation wrapper
  * A CCPP-physics submodule issue ([#565](https://github.com/NCAR/ccpp-physics/issues/565))
  * A unit conversion bug associated with the calculation of density impacts subsequent calculations of effective radius in Thompson MP that is used in RRTMG, impacting shortwave radiative fluxes.
  * A bug fix has been tested in gfsv16_ccpp global experiments and RRFS experiments. The results show significant impacts on the SW radiative fluxes and subsequently temperature when Thompson MP is used.

**Limitations / Disclaimers**

* The SRW application release at this time only supports horizontal grid resolutions of 3 and 12 km. Users wishing attempting to use finer grid resolutions ( < 3km ) should be aware that the topographic files will not support grid resolutions less than 3 km.  This limitation will hopefully be addressed in an upcoming release.

* 
