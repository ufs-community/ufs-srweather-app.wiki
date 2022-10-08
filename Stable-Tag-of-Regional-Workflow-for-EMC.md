Target platforms (machines) of this wiki page: `wcoss2`, `hera`, and `orion`

### Quick Start Guide
1. Retrieve the **develop** branch of the UFS Short Range Weather Application (SRW App) repository: 
```
   git clone -b develop https://github.com/ufs-community/ufs-srweather-app.git
   cd ufs-srweather-app
```


2. Check out the stable hash of UFS SRW App:
```
   git checkout 27b14f7
```
   - This hash will check out the following hashes of the external components that are specified in `Externals.cfg`:

        | Component   |  Hash        |
        | ----------- | ------------ |
        | UFS_UTILS | ca9bed8 |
        | ufs-weather-model | 52072c5 |
        | UPP | a644aaa |


3. Check out the external components:
```
   ./manage_externals/checkout_externals
```

 
4. Set up the build environment and build executables:
```
   ./devbuild.sh --platform=[machine]
```
where `[machine]` is `wcoss2`, `hera`, or `orion`.


5. Set up the user-specific configuration:
```
   cd ush
   cp config.community.yaml config.yaml (or, cp config.nco.yaml config.yaml)
```
Edit `config.yaml` as needed. 

> Set the following parameters in `config.sh` for the automatic initial-submission and re-submission by `cron` (every 3 minutes in the following example):
```
USE_CRON_TO_RELAUNCH="TRUE"
CRON_RELAUNCH_INTVL_MNTS="3"
```


6. Load the python environment for the workflow:
- On `wcoss2`:
```
   source ../../versions/run.ver.wcoss2
   module use ../../modulefiles
   module load wflow_wcoss2
```

- On `hera` or `orion`:
```
   module use ../../modulefiles
   module load wflow_[machine]
```
In addition, activate conda environment on `hera` or `orion`:
```
   conda activate regional_workflow
```

7. Generate the workflow:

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

- Sample configuration files (`config.yaml`): https://github.com/chan-hoo/ufs-srw-app_sample_config