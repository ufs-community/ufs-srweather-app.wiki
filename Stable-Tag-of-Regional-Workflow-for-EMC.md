### Quick Start Guide
1. Retrieve the **develop** branch of the UFS Short Range Weather Application (SRW App) repository: 
```
   git clone -b develop https://github.com/ufs-community/ufs-srweather-app.git
   cd ufs-srweather-app
```


2. Specify the stable hashes of the external components in `Externals.cfg`:
```
   vim Externals.cfg
```
   - Hashes of the external components (as of 07/13/2021):

        | Component   |  Hash        |
        | ----------- | ------------ |
        | regional_workflow | 81bd3e1 |
        | ufs_utils | ea821358 |
        | ufs_weather_model | 2f1c8e1 |
        | EMC_post | 9fa1e088 |


3. Check out the external components:
```
   ./manage_externals/checkout_externals
```

 
4. Load the necessary modules and set the environment variables:
```
   source env/build_[machine]_[compiler].env
```

where `[machine]` is `hera`, `wcoss_dell_p3`, `wcoss_cray`, or `orion`, and `[compiler]` is `intel`.


5. Build the executables:
```
   mkdir build
   cd build
   cmake .. -DCMAKE_INSTALL_PREFIX=..
   make -j 8 >& build.out &
```


6. Set up the user-specific configuration:
```
   cd ../regional_workflow/ush
   cp config.community.sh config.sh (or, cp config.nco.sh config.sh)
```
Edit `config.sh` as needed. 

> Sample scripts for verification runs:
- Hera: https://github.com/chan-hoo/regional_workflow_config/blob/main/hera/config_community_conus25_metplus_staged.sh
- WCOSS Dell:https://github.com/chan-hoo/regional_workflow_config/blob/main/wcoss_dell/config_community_conus25_metplus_staged.sh
- WCOSS Cray:https://github.com/chan-hoo/regional_workflow_config/blob/main/wcoss_cray/config_community_conus25_metplus_staged.sh
> Sample scripts for observation+verification runs:
- Hera: https://github.com/chan-hoo/regional_workflow_config/blob/main/hera/config_community_conus25_obs_metplus_staged.sh
- WCOSS Dell: https://github.com/chan-hoo/regional_workflow_config/blob/main/wcoss_dell/config_community_conus25_obs_metplus_staged.sh
- WCOSS Cray: https://github.com/chan-hoo/regional_workflow_config/blob/main/wcoss_cray/config_community_conus25_obs_metplus_staged.sh
> Sample scripts for inline post:
- Hera: https://github.com/chan-hoo/regional_workflow_config/blob/main/hera/config_community_conus25_inline_post.sh
- WCOSS Dell: https://github.com/chan-hoo/regional_workflow_config/blob/main/wcoss_dell/config_community_conus25_inline_post.sh
- WCOSS Cray: https://github.com/chan-hoo/regional_workflow_config/blob/main/wcoss_cray/config_community_conus25_inline_post.sh

7. Load the python environment for the workflow:
```
   source ../../env/wflow_[machine].env
```

where `[machine]` is `hera`, `wcoss_dell_p3`, `wcoss_cray`, or `orion`.


8. Generate the workflow:
```
   ./generate_FV3LAM_wflow.sh
```

9. Run the workflow:
```
   cd ../../../expt_dirs/[EXPT_SUBDIR]
   ./launch_FV3LAM_wflow.sh
```
> For automatic resubmission of the workflow using `cron`:

> (1) Automatically:

> Set the parameters in `config.sh` (**Step 6**):
```
USE_CRON_TO_RELAUNCH="TRUE"
CRON_RELAUNCH_INTVL_MNTS="5"
```
> **Note)** If you set the parameters in `config.sh`, you will not need to run Step 9 separately.


> (2) Manually:

> * WCOSS Dell:
```
vim /u/$USER/cron/mycrontab
*/5 * * * * cd [path to ‘expt_dirs’]/test_CONUS_25km_GFSv15p2 && ./ launch_FV3LAM_wflow.sh
```
> * Hera / WCOSS Cray:
```
crontab -e
*/5 * * * * cd [path to ‘expt_dirs’]/test_CONUS_25km_GFSv15p2 && ./ launch_FV3LAM_wflow.sh
```


### References
- [FV3-LAM Users' Guide](https://drive.google.com/file/d/12r9mSHSYgI5O3Whgeit9pIGmfIcoRm7T/view?usp=sharing) for the develop branch of the UFS SRW App and Regional Workflow (Chan-Hoo Jeon, NOAA/NCEP/EMC).

- Sample configuration files (`config.sh`): https://github.com/chan-hoo/regional_workflow_config