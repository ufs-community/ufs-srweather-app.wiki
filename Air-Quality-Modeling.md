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
   ./manage_externals/checkout_externals
```

5. Load the necessary modules and set the environment variables:
```
   source env/build_[machine]_[compiler].env
```

where `[machine]` is `hera` (non-DA and DA), or `wcoss_dell_p3` (non-DA only), and `[compiler]` is `intel`.

6. Build the executables:
```
   mkdir build
   cd build
   cmake .. -DCMAKE_INSTALL_PREFIX=..
   make -j 8 >& build.out &
```

7. Build `fv3gfs_aqm`:
```
   cd ../src/fv3gfs_aqm/NEMS
   gmake -j app=coupledFV3_AQM build >& build_fv3gfs_aqm.out & 
   cd ../../../bin
   cp ../src/fv3gfs_aqm/NEMS/exe/NEMS.x .
```

8. Build `gefs2lbc_para` for GEFS-aerosol LBCs:
```
   ./../conf_cpl/fv3gfs_aqm/build_gefs2clbc.sh
```

9. (only for DA) Build additional components for DA:
- GSI:
```
   ./../conf_cpl/fv3gfs_aqm/build_GSI_hera.sh
```
- JEDI:
```
   ./../conf_cpl/fv3gfs_aqm/build_JEDI_hera.sh
```

10. Replace the control file of UPP:
- Hera:
```
   cp /scratch2/NCEPDEV/naqfc/RRFS_CMAQ/PARM/postxconfig-NT-fv3lam_cmaq.txt ../src/UPP/parm/
```
- WCOSS_dell_p3:
```
   cp /gpfs/dell2/emc/modeling/noscrub/RRFS_CMAQ/PARM/postxconfig-NT-fv3lam_cmaq.txt ../src/UPP/parm/
```

11. Set up the user-specific configuration:
```
   cd ../regional_workflow/ush
   cp config.community.sh config.sh (or, cp config.nco.sh config.sh)
```
Edit `config.sh` as needed. 

12. Load the python environment for the workflow:
```
   source ../../env/wflow_[machine].env
```

where `[machine]` is `hera`, or `wcoss_dell_p3`.

13. Generate the workflow:
```
   ./generate_FV3LAM_wflow.sh
```

14. Run the workflow:
```
   cd [EXPT_BASEDIR]/[EXPT_SUBDIR]
   ./launch_FV3LAM_wflow.sh
```


### References
- [FV3-LAM Users' Guide](https://drive.google.com/file/d/12r9mSHSYgI5O3Whgeit9pIGmfIcoRm7T/view?usp=sharing) for the develop branch of the UFS SRW App and Regional Workflow (Chan-Hoo Jeon, NOAA/NCEP/EMC).