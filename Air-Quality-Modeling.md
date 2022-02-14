### Quick Start Guide
1. Retrieve the **feature/rrfs_cmaq** branch of the UFS Short Range Weather Application (SRW App) repository: 
```
   git clone -b feature/rrfs_cmaq https://github.com/chan-hoo/ufs-srweather-app
   cd ufs-srweather-app
```

2. Select the DA option in RRFS-CMAQ:
```
   vim build_RRFS-CMAQ.sh
```
- Free-forecast (non-DA):
```
   DA_opt="NO"
```
- DA:
```
   DA_opt="YES"
```

3. Build RRFS-CMAQ:
```
   ./build_RRFS-CMAQ.sh
```

4. Replace the control file of UPP:
- Hera:
```
   cp /scratch2/NCEPDEV/naqfc/RRFS_CMAQ/PARM/postxconfig-NT-fv3lam_cmaq.txt src/UPP/parm/
```
- WCOSS_dell_p3:
```
   cp /gpfs/dell2/emc/modeling/noscrub/RRFS_CMAQ/PARM/postxconfig-NT-fv3lam_cmaq.txt src/UPP/parm/
```

5. Set up the user-specific configuration:
```
   cd regional_workflow/ush
   cp [sample script] config.sh
```
Sample scripts can be found in `regional_workflow/ush/sample_config/RRFS-CMAQ (or RRFS-CMAQ-DA)`.

6. Load the python environment for the workflow:
```
   source ../env/wflow_[machine].env
```

where `[machine]` is `hera`, or `wcoss_dell_p3`.

7. Generate the workflow:
```
   ./generate_FV3LAM_wflow.sh
```

8. Run the workflow:
```
   cd [EXPT_BASEDIR]/[EXPT_SUBDIR]
   ./launch_FV3LAM_wflow.sh
```


### References
- [UFS SRW App Users' Guide](https://drive.google.com/file/d/1zyCvHmuL_LWx0Yto6B1GXF04m-n6Kbs2/view?usp=sharing) for the develop branch of the UFS SRW App and Regional Workflow (Chan-Hoo Jeon, NOAA/NCEP/EMC).