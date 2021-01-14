### Quick Start Guide
1. Retrieve the **master** branch of the UFS Short Range Weather Application (SRW App) repository: 
```
   git clone -b master https://github.com/ufs-community/ufs-srweather-app.git
   cd ufs-srweather-app
```

2. Specify the stable hashes of the external components in `Externals.cfg`:
```
   vim Externals.cfg
```
   - Hashes of the external components:

        | Component   |  Hash        |
        | ----------- | ------------ |
        | regional_workflow | |
        | ufs_utils |  |
        | ufs_weather_model |  |
        | EMC_post | |

3. Check out the external components:
```
   ./manage_externals/checkout_externals
```
 
4. Load the necessary modules and set the environment variables:
```
   cd env
   source build_[machine]_[compiler].env
```