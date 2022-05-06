This page is under construction...

# Code Management Policies for the Authoritative _ufs-srweather-app_ and _regional_workflow_ Repositories

## Summary

The ufs-srweather-app and regional_workflow repositories will each maintain a main branch for development called **develop**.
 * **develop** is the main branch where the HEAD always reflects the latest development changes. This is where pull requests (PRs) will be merged.
 * In ufs-srweather-app, **develop** will point to regularly updated hashes for individual sub-components, including _regional_workflow_.

**Two tiers of testing:** (1) fundamental and (2) comprehensive. Both use the established workflow end-to-end (WE2E) testing framework.
* Fundamental testing will represent a lightweight set of tests that can be automated and run regularly on each Level 1 platform.
* Comprehensive testing is currently in development. It will involve set of tests that check each component for stability and functionality on all supported platforms. Assuming tests are successful, these new hashes will be updated in the **develop** branch for each component. 

Development of the UFS Short-Range Weather App and its subcomponents, such as the regional workflow, is typically done on a user's fork. 
* Feature branches: when developing a new feature, improving an old feature, or other change; should be associated with a Github issue.
* Bug fix branches: functionally the same as feature branches, but for fixing specific bugs; should be associated with a Github issue.
* Text-only branches: for adding changes (such as documentation) that do not affect code or functionality. 
All changes to develop and release branches should be handled via Github’s “Pull Request” (PR) functionality, from a feature, bug-fix, or text-only branch in the developer’s fork.

Before opening a PR, a minimum set of tests should be run:
* At least one end-to-end test (preferably a fundamental test suite) should be run on at least one supported platform.
* Any new functionality should be tested explicitly, and tests should be described in detail in the PR message. Depending on the impact of this functionality, this test should be added to the suite of fundamental or comprehensive tests.
* A developer may open a draft PR prior to meeting all of these requirements, but they must be met prior to opening the PR for review
* A PR should be reviewed and approved by at least two code managers.

Release branches will be branched from develop according to the UFS development schedule and will be used for testing and bug-fixing of the semi-frozen/”slushed” code prior to official releases.

## Fundamental vs. Comprehensive Tests
Currently, the `ufs-srweather-app` and `regional_workflow` changes are tested using the Workflow End-to-End (WE2E) testing system, which is maintained in the `regional_workflow` repository. In the future, the scope and manner of these tests will be expanded to include unit tests and proper regression tests.

The tiered structure of testing (fundamental vs. comprehensive) balances the need for extensive testing with the cost of extensive testing. The `ufs-srweather-app` is a large, complex, and ever-expanding system. Due to its size and complexity, it has numerous failure modes, and it would be impossible for even the most careful programmer to anticipate all of them. For example, many issues only show up at high resolutions, with large domains, with long forecast times, or with some combination of any of these factors. To catch as many issues as possible, a wide range of tests must be conducted, and due to the variety of platforms the App is run on, these same tests must be conducted on many machines. It would be impossible, given any realistic set of resources, to run every possible test on every supported platform for every code change. This reality motivates the decision to split the suite of tests into two. 

A fundamental test suite is a small set of relatively inexpensive tests. The list of tests will soon be contained within the `regional_workflow/WE2E` directory. The list may contain a limited set of platform-specific tests (e.g., for tests retrieving data directly from HPSS resources or for NCO/operational configurations that require access to platform-specific data), but should generally be uniform across platforms.

An example of what a fundamental test suite would look like (see regional_workflow/tests/WE2E for more details about each individual test):

* grid_CONUS_25km_GFDLgrid_ics_FV3GFS_lbcs_FV3GFS_suite_GFS_v16
* grid_GSD_HRRR_AK_50km_ics_RAP_lbcs_RAP_suite_GSD_SAR
* grid_RRFS_CONUS_13km_ics_HRRR_lbcs_RAP_suite_RRFS_v1beta
* grid_RRFS_CONUS_25km_ics_FV3GFS_lbcs_FV3GFS_suite_GFS_v15p2
* grid_RRFS_CONUS_25km_ics_HRRR_lbcs_HRRR_suite_HRRR
* grid_RRFS_SUBCONUS_3km_ics_FV3GFS_lbcs_FV3GFS_suite_GFS_v16

These are mostly low-resolution tests and cover a wide scope of capabilities (see `regional_workflow` for more details)--wide enough to be fairly confident that there are no major, obvious faults in the underlying code.

The comprehensive test suite will include the entire set of WE2E tests. While efforts will be made to keep this set of tests as comprehensive as possible, it is possible to consolidate some tests. For example, if a new physics suite is introduced, it may be possible to change an existing test to use this suite rather than creating an entirely new test.

## Keeping the Testing Suite Up-to-Date
When new capabilities are added or new bugs/issues are discovered, developers should create and/or modify tests to account for these conditions. Code developers introducing new capabilities should work with code managers to provide the proper configuration files, data, and other information necessary to create new tests for these capabilities.

As old capabilities are deprecated (e.g., old CCPP suites, obsolete namelist options, etc.), tests which make use of these deprecated capabilities will be removed or repurposed.

## Contributor Requirements: Preparing code for contribution to the UFS SRW Application

### All modifications

* Should follow the “Code and Configuration Standards” section of this document
  * If possible, run a fundamental test suite on one supported platform and report on the outcome in PR template.
  * If changes are made to regional_workflow, a corresponding PR to ufs-srweather-app should also be opened to update the regional_workflow hash

### Modifying existing code
* For changes in the regional_workflow/scripts directory, developers should follow the NCO Guidelines for what is incorporated in each layer as closely as possible. 
* Modifications should not break any existing supported capabilities on any supported platforms. 
* Developers will not be required to run tests on all supported platforms, but if a failure is pointed out by another reviewer (or by automated testing) then the developer should work with reviewers and code managers to ensure the problem is resolved prior to merging.
* Developers should ensure their contributions work with the most recent version of the ufs-srweather-app, including all the specific up-to-date hashes of each subcomponent.
* Developers adding a new capability should include documentation on how to use this capability in the appropriate section of the pull request message, and consider updating the existing “readthedocs” documentation in the ufs-srweather-app repository to include it.

### Adding new components
* Components should have a mechanism for portability and platform-independence; code that is included in the UFS SRW App should not be tied to specific platforms. 
* New components should be able to build using the standard supported NCEPLIBS environment (currently hpc-stack).
* New entries in Externals.cfg should only be repositories from “official” sources; either the ufs-community GitHub organization or another project organization.


