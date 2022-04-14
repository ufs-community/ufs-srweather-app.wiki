### Quick Start Guide
1. Clone the appropriate branch for your purpose: 
- FV3GFS-AQM:
```
   git clone -b rrfs-cmaq https://github.com/chan-hoo/ufs-srweather-app
   cd ufs-srweather-app
```
- Prototype of the UFS Weather Model (+AQM):
```
   git clone -b rrfs-cmaq_uwm https://github.com/chan-hoo/ufs-srweather-app
   cd ufs-srweather-app
```

2. Build RRFS-CMAQ:
```
   ./build_srw_app.sh --app=AQM
```
Note) DA is not available in this version.

3. Set up the user-specific configuration:
```
   cd regional_workflow/ush
   cp [sample script] config.sh
```
Sample scripts can be found in `regional_workflow/ush/sample_config/`.

4. Load the python environment for the workflow:
```
   source ../../env/wflow_[machine].env
```
where `[machine]` is `hera`, or `wcoss_dell_p3` for FV3GFS-AQM, but the prototype is only available on `hera`.

5. Generate the workflow:
```
   ./generate_FV3LAM_wflow.sh
```

6. Run the workflow:
```
   cd [EXPT_BASEDIR]/[EXPT_SUBDIR]
   ./launch_FV3LAM_wflow.sh
```


### References
- [UFS SRW App Users' Guide](https://drive.google.com/file/d/1zyCvHmuL_LWx0Yto6B1GXF04m-n6Kbs2/view?usp=sharing) for the develop branch of the UFS SRW App and Regional Workflow (Chan-Hoo Jeon, NOAA/NCEP/EMC).