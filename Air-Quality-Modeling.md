This page is for the `main_aqm` branch to support Air Quality Modeling (AQM) and Smoke and Dust (SD). This is available on `Ursa`, `Orion`, `derechho`, `GaeaC6`, and `Hercules` as of 5/6/2026. 

### Quick Start Guide
1. Clone the "**main_aqm**" branch of the authoritative repository: 
   ```
   git clone -b main_aqm https://github.com/ufs-community/ufs-srweather-app.git
   cd ufs-srweather-app/sorc
   ```

2. Build the app:
   - Air Quality Modeling (coupled):
   ```
   ./manage_externals/checkout_externals -e Externals_aqm.cfg
   ./app_build.sh -a=ATMAQ
   ```

   - Smoke and Dust (uncoupled):
   ```
   ./manage_externals/checkout_externals -e Externals_smoke_dust.cfg
   ./app_build.sh
   ```

3. Set up the user-specific configuration:
   ```
   cd ../parm
   cp config.[application].yaml config.yaml
   ```
   Where `[application]` is `aqm` for air quality modeling, or`smoke_dust` for smoke/dust modeling.

   Modify the following parameters in `config.yaml` for user-specific environment as needed:
   ```
   user:
     MACHINE: [hera/orion/hercules/gaea-c6]
     ACCOUNT: [account name]
     #  WARMSTART_CYCLE_DIR: '/path/to/warm/start/files'
   task_get_extrn_ics:
     EXTRN_MDL_SOURCE_BASEDIR_ICS: /path/to/file/for/hera # hera
     #  EXTRN_MDL_SOURCE_BASEDIR_ICS: /path/to/file/for/orion/hercules # orion/hercules
     #  EXTRN_MDL_SOURCE_BASEDIR_ICS: /path/to/file/for/gaea-c6 # gaea-c6
   task_get_extrn_lbcs:
     EXTRN_MDL_SOURCE_BASEDIR_LBCS: /path/to/file/for/hera # hera
     #  EXTRN_MDL_SOURCE_BASEDIR_LBCS: /path/to/file/for/orion/hercules # orion/hercules
     #  EXTRN_MDL_SOURCE_BASEDIR_LBCS: /path/to/file/for/gaea-c6  # gaea-c6
   ```

   Set the following parameters in `config.yaml` for the automatic initial-submission and re-submission by `cron`:
   ```
   workflow:
     USE_CRON_TO_RELAUNCH: true
     CRON_RELAUNCH_INTVL_MNTS: 3
   ```
   This means that `cron` will submit the launch script every 3 minutes. Note that you should create your crontab with "crontab -e" first, if this is your first time using `cron`.

4. Load the Python environment for the workflow:

   ```
   module purge  (module reset for Gaea-C6)
   source ../versions/run.ver_[machine]
   module use ../modulefiles
   module load wflow_[machine]
   ```
   Where `[machine]` is `hera`, `orion`, `hercules`, or `gaea-c6`.

5. Generate the workflow:
   ```
   ./generate_FV3LAM_wflow.py
   ```

6. Run the workflow only if `USE_CRON_TO_RELAUNCH: true` was not set in `config.yaml`(see Step 3 for the automatic resubmission by cron):
   ```
   cd ../../expt_dirs/[EXPT_SUBDIR]
   ./launch_FV3LAM_wflow.sh
   ```
   Repeat this launch command until you have `SUCCESS` or `FAILURE` on your terminal window. 
