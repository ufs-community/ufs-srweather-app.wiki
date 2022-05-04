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
