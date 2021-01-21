# 1. Check out the code:

```
   git clone -b release/public-v1 https://github.com/ufs-community/ufs-srweather-app.git
   cd ufs-srweather-app
```

Then, check out the submodules for the SRW application. 

```
   ./manage_externals/checkout_externals
```

# 2. Prepare to Build

See this [link](https://github.com/ufs-community/ufs-srweather-app/wiki/Supported-Platforms-and-Compilers) to determine the level of support for your platform and compiler. You will need to know if your platform is pre-configured, configurable, limited-test, or build-only.

## Build Libraries (if not on a pre-configured platform)

There are a number of prerequisite libraries that must be installed before building and running this application. If you are running on a pre-configured platform, those libraries are already installed on your system and this step may be skipped.

If you are not running on a pre-configured platform, you will need to build the required libraries. The [NCEPLIBS-external wiki page](https://github.com/NOAA-EMC/NCEPLIBS-external/wiki) is the starting point for building the libraries.

Once you have the prerequisite libraries built, the workflow must be able to find them, via the environment variable `NCEPLIBS_DIR`. If you followed the instructions on the NCEPLIBS-external wiki page, the `NCEPLIBS_DIR` should be set to `$WORK/NCEPLIBS-ufs-v1.1.0`. On some systems (Stampede2, for example), you MUST source this file in your .bashrc or equivalent script in order for compute nodes to find it. For example, you would add the following to your .bashrc:
```
source $WORK/NCEPLIBS-ufs-v1.1.0/bin/setenv_nceplibs.sh
```

# 3. Set up the build environment:

Instructions for loading the proper modules and/or setting the correct environment variables for can be found in the `env/` directory in files named build_\<platform>_\<compiler>.env. The commands in those files can be directly copy-pasted to the command line or the file can sourced. You may need to modify certain variables such as the path to NCEP libraries for your individual platform or the use of _setenv_ rather than _export_ depending on your environment:

```
   $ ls -l env/
   -rw-rw-r-- 1 user ral 466 Jan 21 08:41 build_cheyenne_intel.env
   -rw-rw-r-- 1 user ral 461 Jan 21 08:41 build_hera_intel.env
   -rw-rw-r-- 1 user ral 543 Jan 21 08:41 build_jet_intel.env
   ...
```


# 4. Build the executables:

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


# 5. Generate the workflow experiment:

```
   cd ../regional_workflow/ush
   cp config.community.sh config.sh
```
  
Edit ``config.sh`` to set the machine you are running on to ``MACHINE``, use an account you can charge for ``ACCOUNT``, and set the name of the experiment ``EXPT_SUBDIR``.  

```
MACHINE="your machine eg hera, cheyenne"	
ACCOUNT="your account"	
EXPT_SUBDIR="my_expt_name"
```

If you have access to the NOAA HPSS from the machine you are running on, those changes should be sufficient; however, if that is not the case (for example, on Cheyenne), **or** if you have pre-staged the initialization data, the following parameters should also be set: 

```		
USE_USER_STAGED_EXTRN_FILES="TRUE"	
EXTRN_MDL_SOURCE_BASEDIR_ICS="/path-to/model_data/FV3GFS"	
EXTRN_MDL_FILES_ICS=( "gfs.atmanl.nemsio" "gfs.sfcanl.nemsio" )	
EXTRN_MDL_SOURCE_BASEDIR_LBCS="/path-to/model_data/FV3GFS"	
EXTRN_MDL_FILES_LBCS=( "gfs.atmf003.nemsio" "gfs.atmf006.nemsio" )	
```

The path-to/model_data used for the initial and lateral boundary conditions (ICs/LBCs) for the GST case can be set to: 

Cheyenne: 
```
/glade/p/ral/jntp/UFS_SRW_app/staged_extrn_mdl_files
```

Hera: 
```
/scratch2/BMC/det/UFS_SRW_app/v1p0/model_data
```


You will need to load the appropriate python environment for the workflow.  The workflow requires Python 3, with the packages 'PyYAML', 'Jinja2', and 'f90nml' available. This python environment has already been set up, and can be activated in the following way: 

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
   module use -a /glade/p/ral/jntp/UFS_SRW_app/modules/
   module load rocoto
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

# 6. Run the workflow:

Go to the experiment directory
```
   cd $EXPTDIR
```
And run the workflow using the script:
```
   ./launch_FV3LAM_wflow.sh
```

Or manually calling Rocoto:
```
   rocotorun -w FV3LAM_wflow.xml -d FV3LAM_wflow.db -v 10
   rocotostat -w FV3LAM_wflow.xml -d FV3LAM_wflow.db -v 10
```

For automatic resubmission of the workflow (every 3 minutes), the following line can be added to the user's crontab (use "crontab -e" to edit the cron table):

```
   */3 * * * * cd /glade/p/ral/jntp/$USER/expt_dirs/test_CONUS_25km_GFSv15p2 && /glade/p/ral/jntp/tools/rocoto/rocoto-1.3.1/bin/rocotorun -w FV3LAM_wflow.xml -d FV3LAM_wflow.db -v 10
```