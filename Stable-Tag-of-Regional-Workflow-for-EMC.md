Target platforms (machines) of this wiki page: `hera`, `orion`

### Quick Start Guide
1. Retrieve the **develop** branch of the UFS Short Range Weather Application (SRW App) repository: 
```
   git clone -b develop https://github.com/ufs-community/ufs-srweather-app.git
   cd ufs-srweather-app
```


2. Check out the stable hash of UFS SRW App:
```
   git checkout 032afc2
```
   - This hash will check out the following hashes of the external components that are specified in `Externals.cfg`:

        | Component   |  Hash        |
        | ----------- | ------------ |
        | regional_workflow | b17ac12 |
        | UFS_UTILS | c5cfcf4 |
        | ufs-weather-model | 65cf401 |
        | UPP | 8767929 |


3. Check out the external components:
```
   ./manage_externals/checkout_externals
```

 
4. Set up the build environment and build executables:
```
   ./devbuild.sh --platform=[machine] --bin-dir=exec
```
where `[machine]` is `hera` or `orion`.


5. Set up the user-specific configuration:
```
   cd regional_workflow/ush
   cp config.community.sh config.sh (or, cp config.nco.sh config.sh)
```
Edit `config.sh` as needed. Make sure that `EXEC_SUBDIR="exec"` is added to `config.sh`. 

> Set the following parameters in `config.sh` for the automatic re-submission by `cron`:
```
USE_CRON_TO_RELAUNCH="TRUE"
CRON_RELAUNCH_INTVL_MNTS="5"
```

> Sample scripts can be found on https://github.com/chan-hoo/regional_workflow_config


6. Load the python environment for the workflow:
```
   module use ../../modulefiles
   module load wflow_[machine]
```
where `[machine]` is `hera` or `orion`.

In addition, activate conda environment only on `hera` or `orion`:
```
   conda activate regional_workflow
```

7. Generate the workflow:
```
   ./generate_FV3LAM_wflow.sh
```
or
```
   python3 generate_FV3LAM_wflow.py
```

8. Run the workflow only if `USE_CRON_TO_RELAUNCH="TRUE"` was not set in `config.sh`:
```
   cd ../../../expt_dirs/[EXPT_SUBDIR]
   ./launch_FV3LAM_wflow.sh
```


### References
- [UFS SRW App Users' Guide](https://drive.google.com/file/d/1zyCvHmuL_LWx0Yto6B1GXF04m-n6Kbs2/view?usp=sharing) for the develop branch of the UFS SRW App and Regional Workflow (Chan-Hoo Jeon, NOAA/NCEP/EMC).

- Sample configuration files (`config.sh`): https://github.com/chan-hoo/regional_workflow_config