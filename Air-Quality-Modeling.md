### Quick Start Guide (Online-CMAQ)
1. Clone the `rrfs-cmaq_uwm` branch: 
```
   git clone -b rrfs-cmaq_uwm https://github.com/chan-hoo/ufs-srweather-app
   cd ufs-srweather-app
```

2. Check out the common external components:
```
   ./manage_externals/checkout_externals
```

3. Build Online-CMAQ:
```
   ./devbuild.sh -p=[machine] -a=ATMAQ
```
where `[machine]` is `hera`, or `orion`.

Note) DA is not available in this version.

4. Set up the user-specific configuration:
```
   cd regional_workflow/ush
   cp [sample script] config.sh
```
Sample scripts can be found in `regional_workflow/ush/sample_config/`.

5. Load the python environment for the workflow:
```
   module use ../../modulefiles
   module load wflow_[machine]
   conda activate regional_workflow
```
where `[machine]` is `hera`, or `orion`.

6. Generate the workflow:
```
   ./generate_FV3LAM_wflow.sh
```

7. Run the workflow:
```
   cd [EXPT_BASEDIR]/[EXPT_SUBDIR]
   ./launch_FV3LAM_wflow.sh
```


### References
- [UFS SRW App Users' Guide](https://drive.google.com/file/d/1zyCvHmuL_LWx0Yto6B1GXF04m-n6Kbs2/view?usp=sharing) for the develop branch of the UFS SRW App and Regional Workflow (Chan-Hoo Jeon, NOAA/NCEP/EMC).