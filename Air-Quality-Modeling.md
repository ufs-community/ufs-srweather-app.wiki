### Quick Start Guide
1. Retrieve the **feature/rrfs_cmaq** branch of the UFS Short Range Weather Application (SRW App) repository: 
```
   git clone -b feature/rrfs_cmaq https://github.com/chan-hoo/ufs-srweather-app
   cd ufs-srweather-app
```

2. Select options for RRFS-CMAQ:
```
   cd conf_cpl
   vim update_conf_rrfs_cmaq.sh
```
- DA_opt: "NO" (free forecast, non-DA); "YES" (DA)
- `MACHINE` is auto-detected. "hera" or "wcoss_dell_p3" for non-DA, "hera" for DA.

3. Update the configuration files for RRFS-CMAQ:
```
   ./update_conf_rrfs_cmaq.sh
```

4. Check out the external components:
```
   cd ..
   ./manage_externals/checkout_externals
```

5. Build the executables of the external components:
```
   ./devbuild.sh
```
PLATFORM (MACHINE) will be auto-detected by the script.

6. Build `fv3gfs_aqm`:
```
   cd conf_cpl/fv3gfs_aqm
   ./build_fv3gfs_aqm.sh
```

7. Build `gefs2lbc_para` for GEFS-aerosol LBCs:
```
   ./build_gefs2clbc.sh
```

8. (only for DA) Build additional components for DA:
- GSI:
```
   ./build_GSI_hera.sh
```
- JEDI:
```
   ./build_JEDI_hera.sh
```

9. Replace the control file of UPP:
- Hera:
```
   cp /scratch2/NCEPDEV/naqfc/RRFS_CMAQ/PARM/postxconfig-NT-fv3lam_cmaq.txt ../../src/UPP/parm/
```
- WCOSS_dell_p3:
```
   cp /gpfs/dell2/emc/modeling/noscrub/RRFS_CMAQ/PARM/postxconfig-NT-fv3lam_cmaq.txt ../../src/UPP/parm/
```

10. Set up the user-specific configuration:
```
   cd ../../regional_workflow/ush
   cp [sample script] config.sh
```
Sample scripts can be found in `conf_cpl/fv3gfs_aqm/sample_config`.

11. Load the python environment for the workflow:
```
   source ../../env/wflow_[machine].env
```

where `[machine]` is `hera`, or `wcoss_dell_p3`.

12. Generate the workflow:
```
   ./generate_regional_wflow.sh
```

13. Run the workflow:
```
   cd [EXPT_BASEDIR]/[EXPT_SUBDIR]
   ./launch_regional_wflow.sh
```


### References
- [UFS SRW App Users' Guide](https://drive.google.com/file/d/1zyCvHmuL_LWx0Yto6B1GXF04m-n6Kbs2/view?usp=sharing) for the develop branch of the UFS SRW App and Regional Workflow (Chan-Hoo Jeon, NOAA/NCEP/EMC).