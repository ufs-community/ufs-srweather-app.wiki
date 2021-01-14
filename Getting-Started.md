1. Check out the code:

```
   git clone -b release/public-v1 https://github.com/ufs-community/ufs-srweather-app.git
   cd ufs-srweather-app
```

Then, check out the submodules for the SRW application. 

```
   ./manage_externals/checkout_externals
```

2. Set up the build environment:

Instructions for loading the proper modules and/or setting the correct environment variables for can be found in the `docs/` directory in files named README_\<platform>_\<compiler>.txt. For the most part the commands in those files can be directly copy-pasted, but you may need to modify certain variables such as the path to NCEP libraries for your individual platform:

```
   $ ls -l docs/
   -rw-rw-r-- 1 user ral 1228 Oct  9 10:09 README_cheyenne_intel.txt
   -rw-rw-r-- 1 user ral 1134 Oct  9 10:09 README_hera_intel.txt
   -rw-rw-r-- 1 user ral 1228 Oct  9 10:09 README_jet_intel.txt
   ...
```
Note that these readme files also contain instructions on cloning the repository and checking out the submodules; you can skip these steps as they were already completed above.

3. Build the executables:

```
   mkdir build
   cd build
```

Run cmake to set up the Makefile, then run make

```
   cmake .. -DCMAKE_INSTALL_PREFIX=..
   make -j 8
```

If this step is successful, there should be twelve executables in ``ufs-srweather-app/bin`` including an executable for the model ``NEMS.exe``.

4. Generate the workflow experiment:

```
   cd ../regional_workflow/ush
   cp config.community.sh config.sh
```
  
Edit ``config.sh`` to use an account you can charge to ``ACCOUNT``, and the name of the experiment ``EXPT_SUBDIR``.  For Cheyenne, the following parameters should be set:

```
MACHINE="cheyenne"
ACCOUNT="my_account"
EXPT_SUBDIR="my_expt_name"
USE_USER_STAGED_EXTRN_FILES="TRUE"
EXTRN_MDL_SOURCE_BASEDIR_ICS="/glade/p/ral/jntp/UFS_SRW_app/staged_extrn_mdl_files/FV3GFS"
EXTRN_MDL_FILES_ICS=( "gfs.atmanl.nemsio" "gfs.sfcanl.nemsio" )
EXTRN_MDL_SOURCE_BASEDIR_LBCS="/glade/p/ral/jntp/UFS_SRW_app/staged_extrn_mdl_files/FV3GFS"
EXTRN_MDL_FILES_LBCS=( "gfs.atmf003.nemsio" "gfs.atmf006.nemsio" )
```
and the proper rocoto environment should be set up; on Cheyenne you can load the module like this:

```
module use -a /glade/p/ral/jntp/UFS_SRW_app/modules/
module load rocoto
```
Load the appropriate python environment for the workflow.  The workflow requires Python 3, with the packages 'PyYAML', 'Jinja2', and 'f90nml' available. This python environment has already been set up, and can be activated in the following way: 

On Jet or Hera:
```
   module use -a /contrib/miniconda3/modulefiles
   module load miniconda3
   conda activate regional_workflow
```

On Orion:
```
   module use -a /apps/contrib/miniconda3-noaa-gsl/modulefiles
   module load miniconda3
   conda activate regional_workflow
```

On Cheyenne:
```
   module load ncarenv
   ncar_pylib /glade/p/ral/jntp/UFS_SRW_app/ncar_pylib/regional_workflow
```

On WCOSS Dell:
```
   module load python/3.6.3
   module use /usrx/local/nceplibs/dev/modulefiles 
   module load srw-app-python/1.0.0
```

On WCOSS Cray:
```
   module load python/3.6.3
   module use /usrx/local/nceplibs/modulefiles 
   module load srw-app-python/1.0.0
```

Then generate the workflow:
   
```
   ./generate_FV3LAM_wflow.sh
```

5. Run the workflow:

Using the script:
```
   cd $EXPTDIR
   ./launch_FV3LAM_wflow.sh
```

Or manually:
```
   cd $EXPTDIR
   rocotorun -w FV3LAM_wflow.xml -d FV3LAM_wflow.db -v 10
   rocotostat -w FV3LAM_wflow.xml -d FV3LAM_wflow.db -v 10
```

For automatic resubmission of the workflow (every 3 minutes), the following line can be added to the user's crontab (use "crontab -e" to edit the cron table):

```
   */3 * * * * cd /glade/p/ral/jntp/$USER/expt_dirs/test_CONUS_25km_GFSv15p2 && /glade/p/ral/jntp/tools/rocoto/rocoto-1.3.1/bin/rocotorun -w FV3LAM_wflow.xml -d FV3LAM_wflow.db -v 10
```