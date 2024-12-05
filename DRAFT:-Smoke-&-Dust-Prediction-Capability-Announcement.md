**Ravan Ahmadov<sup>1</sup>, Haiqin Li<sup>2</sup>, Johana Romero-Alvarez<sup>2</sup>, Jordan Schnell<sup>2</sup>, Sudheer Bhimireddy<sup>2</sup>, Eric James<sup>1</sup>, Ka Yee Wong<sup>3</sup>, Ming Hu<sup>1</sup>, Jacob Carley<sup>4</sup>, Partha Bhattacharjee<sup>4</sup>, Barry Baker<sup>5</sup>, Georg Grell<sup>1</sup>, Chuanyu Xu<sup>6</sup>, Shobha Kondragunta<sup>6</sup>, Fangjun Li<sup>7</sup>, Samuel Trahan<sup>2</sup>, Margaret Marvin<sup>5</sup>, Chan-Hoo Jeon<sup>8</sup>, Ben Koziol<sup>8</sup>, Jong Kim<sup>8</sup>, and Gillian Petro<sup>8</sup>**

_<sup>1</sup>NOAA/GSL, Boulder, USA; <sup>2</sup>CU Boulder, CIRES, Boulder, USA; <sup>3</sup>CSU/CIRA, Fort Collins, USA; <sup>4</sup>NOAA/EMC, College Park, USA; <sup>5</sup>NOAA/ARL, College Park, USA; <sup>6</sup>NOAA/NESDIS, College Park, USA; <sup>7</sup>SDSU, Brookings, USA; <sup>8</sup>NOAA/EPIC, College Park, USA_

The Earth Prediction Innovation Center (EPIC) and the Unified Forecast System (UFS) community are proud to announce the addition of a smoke and dust prediction capability within the Short-Range Weather (SRW) Application. The Short-Range Weather – Smoke and Dust (SRW-SD) prediction capability is available on an SRW App feature branch: https://github.com/ufs-community/ufs-srweather-app/tree/main_aqm. SRW-SD is a port of the Rapid Refresh Forecast System – Smoke and Dust (RRFS-SD)<sup>1,2,3</sup> component and represents an important step in the SRW-RRFS convergence process. The `main_aqm` SRW App feature branch is targeted to be merged with SRW’s `develop` branch in 2025 as the UFS community works to resolve external RRFS dependencies.

Documentation for the new SRW-SD capability can be found in the [SRW App User's Guide](https://ufs-srweather-app.readthedocs.io/en/develop/UsersGuide/BuildingRunningTesting/SRW-SD.html).

Smoke and dust modeling is an essential component of integrated modeling systems, as aerosol concentrations provide critical feedback in weather simulations and can adversely affect human health. In weather modeling, smoke and dust particles affect solar radiation, atmospheric temperatures, and precipitation patterns<sup>4</sup>. Smoke and dust particles also pose respiratory and cardiovascular risks, especially for vulnerable populations<sup>5</sup>. Releasing this new capability within the SRW App will accelerate scientific collaboration in the smoke and dust modeling community and pave the way for future improvements to the modeling system. This approach aligns with the UFS’s role as a community-driven Earth system modeling framework designed to advance weather forecasting by integrating research, development, and operational tools.

RRFS-SD (and SRW-SD) is a coupled Finite-Volume Cubed-Sphere Dynamical Core (FV3-coupled), offline aerosol model with three tracers of smoke, fine dust, and coarse particulate matter. Anthropogenic and biogenic emissions, gas, and aerosol chemistry are not included. RRFS-SD is the next generation of the HRRR-Smoke forecasting system<sup>6</sup>. The SRW-SD configuration can be simulated on a 3-km grid covering North America, and it produces deterministic and ensemble forecasts every hour out to 18 hours. RRFS-SD uses the High-Resolution Rapid Refresh (HRRR) as part of the FV3_HRRR_gf physics suite<sup>7</sup>. This physics suite is similar to the National Oceanic and Atmospheric Administration (NOAA) operational HRRR v4 suite<sup>8,9</sup>, with the addition of the Grell-Freitas deep convective parameterization<sup>10</sup>. The SRW-SD capability produces the following fields:

* Hourly Wildfire Potential
* Smoke Emissions
* Near-Surface Smoke
* Vertically Integrated Smoke
* Near-Surface Fine Dust
* Near-Surface Course Dust
* Vertically Integrated Dust
* Visibility

Notable changes associated with the SRW-SD `main_aqm` branch include:

* Addition of three tasks to the SRW App workflow:
  * `smoke_dust` ⇒ Generates parameter files for smoke and dust for use by the UFS Weather Model.
  * `prepstart` ⇒ Adds smoke and dust fields to the initial conditions (ICs) files from the restart file in the previous cycle.
  * `upp_post` ⇒ Performs post-processing with the Unified Post Processor (UPP). This post-processor is NCO-compliant.
* Addition of diagnostic and prognostic field plotting capabilities related to aerosol and fire-related indices.
* Refactoring of the code structure to align with NCO standards.
* Addition of Python `ush` scripts to prepare smoke- and dust-related ICs for input into the UFS.

The SRW-SD capability underwent initial scientific validation. Interactive plots from a simulation spanning an August 1-10, 2019 forecast were created using the SRW-SD’s prognostic PM2.5 field and in situ measurements of PM2.5 aggregated by the MELODIES MONET<sup>11</sup> model evaluation framework. During this period, fires primarily impacted Washington State. The SRW-SD model only considers PM2.5 emissions from fires, not other sources such as vehicles. As a result, in areas without active fires, low PM2.5 values are output by the model.

| ![Surface Dust Concentration](https://github.com/ufs-community/ufs/blob/master/bin/smoke-dust-capability-announcement/sfc_dust_Aug1-10.gif?raw=true) | ![Surface Smoke Concentration](https://github.com/ufs-community/ufs/blob/master/bin/smoke-dust-capability-announcement/sfc_smoke_Aug1-10.gif?raw=true) |
| --- | --- |

*Simulated hourly near-surface smoke and dust concentrations from an experimental SRW-SD forecast spanning August 1-10, 2019.*

Future development pathways for the SRW-SD capability include full integration with the SRW App as part of a 2025 SRW App release, user-defined modeling domains, customized factor selection to tailor scientific experiments, surface data pre-processing flags for finer-scale controls of data quality, and full end-to-end testing against established baselines.

The `main_aqm` branch is tested on the following Tier-1 Research and Development High-Performance Computing (RDHPC) systems: Hera, Orion, and Hercules. Interested users can get support by submitting a question through the [GitHub Discussions Q&A page](https://github.com/ufs-community/ufs-srweather-app/discussions/categories/q-a).

## Additional References

1. https://gsl.noaa.gov/research/experimental-models
1. https://macmaq.aqrc.ucdavis.edu/sites/g/files/dgvnsk6036/files/inline-files/3.3%20Ravan%20Ahmadov.pdf
1. https://github.com/ufs-community/ufs-weather-model/tree/production/RRFS.v1
1. Huang, Xin, and Aijun Ding. “Aerosol as a Critical Factor Causing Forecast Biases of Air Temperature in Global Numerical Weather Prediction Models.” Science Bulletin 66, no. 18 (September 30, 2021): 1917–24. https://doi.org/10.1016/j.scib.2021.05.009.
1. Liu, Yongqiang, Adam Kochanski, Kirk R. Baker, William Mell, Rodman Linn, Ronan Paugam, Jan Mandel, et al. “Fire Behavior and Smoke Modeling: Model Improvement and Measurement Needs for next-Generation Smoke Research and Forecasting Systems.” International Journal of Wildland Fire 28, no. 8 (2019): 570. https://doi.org/10.1071/wf18204.
1. https://rapidrefresh.noaa.gov/hrrr/HRRRsmoke/
1. https://dtcenter.ucar.edu/GMTB/v7.0.0/sci_doc/_h_r_r_r_gf_page.html
1. Dowell, David C., Curtis R. Alexander, Eric P. James, Stephen S. Weygandt, Stanley G. Benjamin, Geoffrey S. Manikin, Benjamin T. Blake, et al. “The High-Resolution Rapid Refresh (HRRR): An Hourly Updating Convection-Allowing Forecast Model. Part I: Motivation and System Description,” August 3, 2022. https://doi.org/10.1175/WAF-D-21-0151.1.
1. https://ccpp-techdoc.readthedocs.io/en/v7.0.0
1. Freitas, Saulo R., Georg A. Grell, Andrea Molod, Matthew A. Thompson, William M. Putman, Claudio M. Santos e Silva, and Enio P. Souza. “Assessing the Grell-Freitas Convection Parameterization in the NASA GEOS Modeling System.” Journal of Advances in Modeling Earth Systems 10, no. 6 (2018): 1266–89. https://doi.org/10.1029/2017MS001251.
1. https://melodies-monet.readthedocs.io/en/stable/
