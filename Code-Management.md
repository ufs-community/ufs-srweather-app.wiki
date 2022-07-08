# Code Management Policies for the Authoritative `ufs-srweather-app` and `regional_workflow` Repositories

## Summary

The `ufs-srweather-app` and `regional_workflow` repositories will each maintain a main branch for development called `develop`.
 * `develop` is the main branch where the HEAD always reflects the latest development changes. This is where pull requests (PRs) will be merged.
 * In `ufs-srweather-app`, `develop` will point to regularly updated hashes for individual sub-components, including `regional_workflow`.

**Two tiers of testing:** (1) fundamental and (2) comprehensive. Both use the established workflow end-to-end (WE2E) testing framework.
* Fundamental testing involves a lightweight set of tests that can be automated and run regularly on each Level 1 platform.
* Comprehensive testing involves a set of tests that check each component for stability and functionality on all supported platforms. Comprehensive tests will therefore be used for updating new hashes. Assuming tests on new hashes are successful, these hashes for each component will be updated in the `develop` branch. 

Development of the UFS Short-Range Weather App and its subcomponents, such as `regional_workflow`, is done on a user's fork. There are three primary types of branches for development on a user's fork:
* **Feature branches:** when developing a new feature, improving an old feature, or other change; should be associated with a Github issue.
* **Bug fix branches:** functionally the same as feature branches, but for fixing specific bugs; should be associated with a Github issue.
* **Text-only branches:** for adding changes (such as documentation) that do not affect code or functionality. 
All changes to develop and release branches should be handled via Github’s “Pull Request” (PR) functionality, from a feature, bug-fix, or text-only branch in the developer’s fork.

Before opening a PR, a minimum set of tests should be run:
* At least one end-to-end test (preferably a fundamental test suite) should be run on at least one supported platform.
* Any new functionality should be tested explicitly, and tests should be described in detail in the PR message. Depending on the impact of this functionality, this test should be added to the suite of fundamental or comprehensive tests.
* A developer may open a draft PR prior to meeting all of these requirements, but they must be met prior to opening the PR for review
* A PR should be reviewed and approved by two reviewers (at least one of whom is a code manager).

Release branches will be branched from develop according to the UFS development schedule and will be used for testing and bug-fixing of the semi-frozen/”slushed” code prior to official releases.

## Fundamental vs. Comprehensive Tests
Currently, the `ufs-srweather-app` and `regional_workflow` changes are tested using the Workflow End-to-End (WE2E) testing system, which is maintained in the `regional_workflow` repository. In the future, the scope and manner of these tests will be expanded to include unit tests and proper regression tests.

The tiered structure of testing (fundamental vs. comprehensive) balances the need for extensive testing with the cost of extensive testing. The `ufs-srweather-app` is a large, complex, and ever-expanding system. Due to its size and complexity, it has numerous failure modes, and it would be impossible for even the most careful programmer to anticipate all of them. For example, many issues only show up at high resolutions, with large domains, with long forecast times, or with some combination of any of these factors. To catch as many issues as possible, a wide range of tests must be conducted, and due to the variety of platforms the App is run on, these same tests must be conducted on many machines. It would be impossible, given any realistic set of resources, to run every possible test on every supported platform for every code change. This reality motivates the decision to split the suite of tests into two. 

The fundamental test suite is a small set of relatively inexpensive tests. Currently, fundamental tests are: 

* grid_RRFS_CONUS_25km_ics_FV3GFS_lbcs_FV3GFS_suite_GFS_v16 
* grid_RRFS_CONUS_13km_ics_FV3GFS_lbcs_FV3GFS_suite_GFS_v16
* grid_SUBCONUS_Ind_3km_ics_FV3GFS_lbcs_FV3GFS_suite_GFS_v16
* grid_SUBCONUS_Ind_3km_ics_HRRR_lbcs_RAP_suite_RRFS_v1beta
* grid_SUBCONUS_Ind_3km_ics_HRRR_lbcs_RAP_suite_HRRR
* grid_SUBCONUS_Ind_3km_ics_HRRR_lbcs_RAP_suite_WoFS_v0

(See `regional_workflow/tests/WE2E` or the list of supported tests in the [SRW App User's Guide](https://ufs-srweather-app.readthedocs.io/en/develop/Tests.html) for more details about each individual test.)

The comprehensive test suite includes the entire set of WE2E tests. While efforts will be made to keep this set of tests as comprehensive as possible, it is possible to consolidate some tests. For example, if a new physics suite is introduced, it may be possible to change an existing test to use this suite rather than creating an entirely new test. When running the WE2E tests for the first time, `run_WE2E_tests.sh` generates a CSV file detailing all possible tests. See the [User's Guide](https://ufs-srweather-app.readthedocs.io/en/develop/WE2Etests.html#the-we2e-test-information-file) for more informationc. 

## Keeping the Testing Suite Up-to-Date
When new capabilities are added or new bugs/issues are discovered, developers should create and/or modify tests to account for these conditions. Code developers introducing new capabilities should work with code managers to provide the proper configuration files, data, and other information necessary to create new tests for these capabilities.

As old capabilities are deprecated (e.g., old CCPP suites, obsolete namelist options, etc.), tests which make use of these deprecated capabilities will be removed or repurposed.

## Contributor Requirements: Preparing code for contribution to the UFS SRW Application

### All modifications

* Should follow the “Code and Configuration Standards” of the [Contributor's Guide](https://github.com/ufs-community/ufs-srweather-app/wiki/Contributor's-Guide)
  * If possible, run a fundamental test suite on at least one supported platform and report on the outcome in PR template.
  * If changes are made to `regional_workflow`, a corresponding PR to `ufs-srweather-app` should also be opened to update the regional_workflow hash

### Modifying existing code
* For changes in the `regional_workflow/scripts` directory, developers should follow the [NCO Guidelines](https://www.nco.ncep.noaa.gov/idsb/implementation_standards/) for what is incorporated in each layer as closely as possible. 
* Modifications should not break any existing supported capabilities on any supported platforms. 
* Developers will not be required to run tests on all supported platforms, but if a failure is pointed out by another reviewer (or by automated testing) then the developer should work with reviewers and code managers to ensure the problem is resolved prior to merging.
* Developers should ensure their contributions work with the most recent version of the ufs-srweather-app, including all the specific up-to-date hashes of each subcomponent.
* Developers adding a new capability should include documentation on how to use this capability in the appropriate section of the pull request message, and consider updating the existing “readthedocs” documentation in the ufs-srweather-app repository to include it.

### Adding new components
* Components should have a mechanism for portability and platform-independence; code that is included in the UFS SRW App should not be tied to specific platforms. 
* New components should be able to build using the standard supported NCEPLIBS environment (currently HPC-Stack).
* New entries in `Externals.cfg` should only be repositories from “official” sources; either the ufs-community GitHub organization or another project organization.


