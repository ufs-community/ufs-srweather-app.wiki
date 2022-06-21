Target platforms (machines) of this wiki page: `wcoss_dell_p3`, `hera`, `orion`

### Quick Start Guide
1. Retrieve the **develop** branch of the UFS Short Range Weather Application (SRW App) repository: 
```
   git clone -b develop https://github.com/ufs-community/ufs-srweather-app.git
   cd ufs-srweather-app
```


2. Check out the stable hash of the external components:
```
   git checkout d0532b5
```
   - This hash will check out the following hashes of the external components that are specified in `Externals.cfg`:

        | Component   |  Hash        |
        | ----------- | ------------ |
        | regional_workflow | 6800643 |
        | UFS_UTILS | 31271f7 |
        | ufs-weather-model | 96dffa1 |
        | UPP | 394917e |


3. Check out the external components:
```
   ./manage_externals/checkout_externals
```

 
4. Set up the build environment and build executables:
```
   ./devbuild.sh --platform=[machine]
```
where `[machine]` is `wcoss_dell_p3`, `hera`, or `orion`.


5. Set up the user-specific configuration:
```
   cd ../regional_workflow/ush
   cp config.community.sh config.sh (or, cp config.nco.sh config.sh)
```
Edit `config.sh` as needed. 

> Sample scripts can be found on https://github.com/chan-hoo/regional_workflow_config


6. Load the python environment for the workflow:
```
   module use ../../modulefiles
   module load wflow_[machine]
```
where `[machine]` is `wcoss_dell_p3`, `hera`, or `orion`.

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

8. Run the workflow:
```
   cd ../../../expt_dirs/[EXPT_SUBDIR]
   ./launch_FV3LAM_wflow.sh
```
For automatic resubmission of the workflow using `cron`:

> Set the parameters in `config.sh` (**Step 5**):
```
USE_CRON_TO_RELAUNCH="TRUE"
CRON_RELAUNCH_INTVL_MNTS="5"
```

### References
- [UFS SRW App Users' Guide](https://drive.google.com/file/d/1zyCvHmuL_LWx0Yto6B1GXF04m-n6Kbs2/view?usp=sharing) for the develop branch of the UFS SRW App and Regional Workflow (Chan-Hoo Jeon, NOAA/NCEP/EMC).

- Sample configuration files (`config.sh`): https://github.com/chan-hoo/regional_workflow_config