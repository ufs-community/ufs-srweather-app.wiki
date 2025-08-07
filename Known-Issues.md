This page documents known issues (and their workarounds, if any) on the SRW App `develop` branch. All release information, including known issues and bugs, is provided on the [Releases](https://github.com/ufs-community/ufs-srweather-app/releases) page under the release in question. 
* [SRW App v3.0.0](https://github.com/ufs-community/ufs-srweather-app/releases/tag/ufs-srw-v3.0.0)
* [SRW App v2.2.0](https://github.com/ufs-community/ufs-srweather-app/releases/tag/ufs-srw-v2.2.0)
* [SRW App v2.1.0](https://github.com/ufs-community/ufs-srweather-app/releases/tag/ufs-srw-v2.1.0)



## Known Issues
* See [Issues](https://github.com/ufs-community/ufs-srweather-app/issues) that have a `bug` label for details on specific bugs. 

* Hercules and Gaea do not automatically load a version of Python in their default environments. Users will need to run `module load python` on those machines or use `module restore` if they previously updated their default environment to include Python.

* If users attempt to build the SRW App code while the SRW workflow module is loaded, the SRW executables may fail to build, showing "undefined reference" errors, such as:
  ```
  [ 14%] Building C object sorc/fre-nctools.fd/shared_lib/CMakeFiles/shared_lib.dir/tool_util.c.o
  /scratch1/BMC/hmtb/kavulich/UFS/workdir/test_develop/2024-03-28/intel/ufs-srweather-app/conda/lib/libicuuc.so.73: undefined reference to 
  `std::condition_variable::wait(std::unique_lock<std::mutex>&)@GLIBCXX_3.4.30'
  make[5]: *** [sorc/grid_tools.fd/shave.fd/CMakeFiles/shave.dir/build.make:103: sorc/grid_tools.fd/shave.fd/shave] Error 1
  make[4]: *** [CMakeFiles/Makefile2:976: sorc/grid_tools.fd/shave.fd/CMakeFiles/shave.dir/all] Error 2
  make[4]: *** Waiting for unfinished jobs....
  ```
  **Solution:**
  Deactivate the workflow conda environment and unload the workflow module before attempting to build new code. For example, on Hera this can be achieved by running:
  ```
  conda deactivate
  module unload wflow_hera
  ```
* Users have reported issues on `gaeac6` where activating the `conda` environment installed by `devbuild.sh` does not work as expected. The subsequent `mamba env create` calls cannot find the recently installed Python. As a workaround, these lines can be added to the `devbuild.sh` script following `source ${CONDA_BUILD_DIR}/etc/profile.d/conda.sh`:
```bash
  # Avoid potential conda path issues on gaeac6
  if [ "${PLATFORM}" = "gaeac6" ]; then
    PATH="${CONDA_BUILD_DIR}/bin:${PATH}"
  fi
```
* Following the update to `spack-stack 1.9.2`, the SRW App will no longer run if `QUILTING: false` is set in an experiment configuration file.  Please ensure that the default setting of `QUILTING: true` in `ush/config_defaults.yaml` is not changed, otherwise your experiment will fail.