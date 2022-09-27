The standard SRW App distribution uses the uncoupled version of the UFS Weather Model (atmosphere-only), while this page shows how to use a coupled version of the SRW App that includes the standard distribution (atmospheric model) plus the Air Quality Model (AQM). 

The AQM is a UFS Application that dynamically couples the Community Multiscale Air Quality (CMAQ) model with the UFS Weather Model through the NUOPC Layer to simulate temporal and spatial variations of atmospheric compositions (e.g., ozone and aerosol compositions). The CMAQ, treated as a column chemistry model, updates concentrations of chemical species (e.g., ozone and aerosol compositions) at each integration time step. The transport terms (e.g., advection and diffusion) of all chemical species are handled by the UFS Weather Model as tracers. 

### Quick Start Guide (Online-CMAQ)
1. Clone the "**online-cmaq**" branch of the forked repository: 
```
   git clone -b online-cmaq https://github.com/chan-hoo/ufs-srweather-app
   cd ufs-srweather-app
   git checkout 160114a
```

2. Check out the common external components:
```
   ./manage_externals/checkout_externals
```

3. Build Online-CMAQ:
```
   ./devbuild.sh -p=[machine] -a=ATMAQ --bin-dir=exec
```
where `[machine]` is `hera`, or `orion`.

- To install the `canopy` version of the ufs-weather-model:
```
   ./devbuild.sh -p=[machine] -a=ATMAQ --bin-dir=exec --canopy
```

4. Set up the user-specific configuration:
```
   cd ush
   cp [sample script] config.yaml
```
Sample scripts can be found in `ush/sample_config/`. Make sure that `EXEC_SUBDIR="exec"` is added to `config.yaml`.

> Set the following parameters in `config.yaml` for the automatic re-submission by `cron`:
```
workflow:
  USE_CRON_TO_RELAUNCH: true
  CRON_RELAUNCH_INTVL_MNTS: 3
```

5. Load the python environment for the workflow:
```
   module use ../modulefiles
   module load wflow_[machine]
   conda activate regional_workflow
```
where `[machine]` is `hera` or `orion`.

6. Generate the workflow:
```
   python3 generate_FV3LAM_wflow.py
```

7. Run the workflow only if `USE_CRON_TO_RELAUNCH: true` was not set in `config.yaml`:
```
   cd [EXPT_BASEDIR]/[EXPT_SUBDIR]
   ./launch_FV3LAM_wflow.sh
```


### References
- [UFS SRW App Users' Guide](https://drive.google.com/file/d/1zyCvHmuL_LWx0Yto6B1GXF04m-n6Kbs2/view?usp=sharing) for the develop branch of the UFS SRW App and the online-cmaq branch of Online-CMAQ (Chan-Hoo Jeon, NOAA/NCEP/EMC).