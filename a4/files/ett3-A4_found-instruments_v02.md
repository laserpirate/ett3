# ett3 A4: found instruments for the North Brooklyn sites, v02

Date: 2026-12-12. Lane F2, for the group. Status: research notes with proposals. Nothing here has been run as an analysis.

Sites: Bushwick Inlet Park and Marsha P. Johnson State Park, East River waterfront, Williamsburg and Greenpoint, Brooklyn.

Topic: applied nucleation (small clusters of woody plants that draw seed-dispersing birds) tested in a dense urban patch network, monitored with sensor nets and records that already exist.

How to read this file:

- "Verified" means the claim was read on a page fetched on 2026-12-12; the URL follows the claim. Pages were read through a fetch tool that returns a summary, so every short quote below should be checked against the live page before it is printed on a sheet.
- "Group file" means the fact comes from the group's own v02 inventory, counts or notes (file named in section E), not from a new web fetch.
- "Proposed", "estimated" and "unverified" are used in their plain sense. All eight monitoring designs in section B are proposed. The nucleation planting itself is proposed; no planting exists yet for this experiment.
- "Found instrument" is the group's own working label, not a term from the literature.

Case-study facts used as design inputs (group files, section E): local fruit-eating birds seldom perch below 1.5 to 2 m; animal-dispersed recruits at Fresh Kills came a mean minimum of 129 m (SD 55) from the nearest source; the group's rings are 100 m (supported), 250 m (derived), 500 m (proposed) and 1000 m (supported, abstract only); the songbird gap rule is 30 m target and 45 m maximum (abstract only, and proposed for frugivores); in New Jersey after 19 years the nucleation model was not supported and isolation from seed sources was the authors' explanation (abstract only).

## A. FloodNet as a model of low-cost, community-sited monitoring

What it is

- FloodNet describes itself as "A network for real-time urban flood monitoring and community flood resilience." Verified: https://www.floodnet.nyc/
- The team is researchers and practitioners at New York University, the City University of New York and New York City government agencies. Verified: https://www.floodnet.nyc/
- Named academic units: NYU Tandon School of Engineering, NYU Center for Urban Science and Progress, CUNY Advanced Science Research Center, CUNY Science and Resilience Institute at Jamaica Bay. Named agency partners: Mayor's Office of Climate and Environmental Justice, Office of Technology and Innovation, Department of Environmental Protection, Department of Transportation. New York Sea Grant is listed as a partner. Verified: https://www.floodnet.nyc/about

What makes it work

1. Low unit cost.
   - The methodology page says the sensor is built from "low-cost components" so that many can be deployed. Verified: https://www.floodnet.nyc/methodology
   - Cost figure: about USD 200 per sensor, as reported in an Eos research spotlight by Sarah Derouin (9 May 2024) on the Mydlarz et al. paper. Verified on that page, which is a science news page, not the project's own page: https://eos.org/research-spotlights/alerting-communities-to-hyperlocalized-urban-flooding
   - A second figure, about USD 250 from a 2022 City slide deck, was seen only in a search summary; the PDF could not be read. Unverified; do not print.
   - No cost figure appears on floodnet.nyc itself (home, about, methodology and community engagement pages checked).
2. A simple sensor that needs no city power or network.
   - An ultrasonic range finder measures the distance to the surface below it; readings are taken "every minute"; the sensor must sit directly above the monitored spot; photos show street sign mounts; data go out over a cellular network. Verified: https://www.floodnet.nyc/methodology
   - Solar panel, battery and LoRa radio in the pilot units; firmware, software and hardware design files public on GitHub; pilot of seven sensors (Gowanus, Hamilton Beach, Rockaway). Verified in the NYU release of 6 Oct 2021: https://engineering.nyu.edu/news/floodnet-hyperlocal-flood-sensors-support-real-time-flood-monitoring-flood-response-and-urban
   - Depth accuracy "better than 25-millimeter accuracy" (Eos wording). Verified: https://eos.org/research-spotlights/alerting-communities-to-hyperlocalized-urban-flooding
   - The paper: Mydlarz et al. 2024, Water Resources Research 60(5); abstract calls the sensors compact, rugged and low-cost and reports 87 sensors in five boroughs. Verified (repository record): https://repository.library.noaa.gov/view/noaa/68675
3. Siting with communities.
   - Sites are chosen by combining resident and agency suggestions, predicted flooding from the City's stormwater and coastal flood maps, and available street infrastructure. Verified: https://www.floodnet.nyc/methodology
   - A public sensor suggestion form is linked from the home page. Verified: https://www.floodnet.nyc/
   - Origin in community work: in 2018 New York Sea Grant and the Jamaica Bay institute trained residents to document flooding with photos; in 2019 those Community Flood Watch partners asked for automated real-time sensors. Verified: https://www.floodnet.nyc/about
   - A Community Engagement Manager was hired in 2023; monthly community office hours run with Waterfront Alliance; a workshop series of three modules covers sensors, data access and resilience priorities. Verified: https://www.floodnet.nyc/about and https://www.floodnet.nyc/community-engagement
4. Open data.
   - Public dashboard: https://dataviz.floodnet.nyc/ (linked from the home page; the dashboard itself was not opened in this run).
   - NYC Open Data, published under the Department of Environmental Protection: sensor metadata (location, install date, a "Tidally Influenced" field) and flood events (start, end, maximum depth, durations, depth time series). An event is a run of "water depth measurements greater than 10 mm". Verified: https://data.cityofnewyork.us/api/views/kb2e-tjy3.json and https://data.cityofnewyork.us/api/views/aq7i-eu5q.json
5. University and city partnership with a path to scale.
   - 2020: collaboration began and first sensors installed. 2022: DEP "commissioned FloodNet to install 500 sensors". 2024: 250 sensors across the five boroughs. Verified: https://www.floodnet.nyc/about
   - The home page links a press release whose URL mentions a dollar amount; the amount is not stated in the page text and is not used here. Unverified.

What the group can borrow (proposed)

- One cheap measurement, taken often, at many points, beats one costly station.
- Let residents and park stewards nominate where instruments go, then filter by a map of predicted exposure and by where something can be mounted.
- Publish the readings in the open, with a plain definition of an "event".
- Pair a research team (design, analysis) with the agencies that own the poles, the parks and the data portal.

Limits for ecology: FloodNet measures water depth over pavement at street poles. It does not measure soil saturation, salinity or anything inside a planting bed. A caveat on its own site: after snow the readings "likely reflect the presence of snow". Verified: https://www.floodnet.nyc/

What is near the sites (group files): 26 FloodNet sensors in the study bbox and 56 in the wider sensor box; 87 flood events for study bbox sensors; one traced event at Richardson St and N 11th St on 2025-10-30, maximum 10.71 in, about 0.7 km from the state park. Counts of all "water level, quality, currents" points: 33 in the map frame, 8 within 1000 m, 3 within 500 m of the sites; the counts file does not split these by network. Map 2 shows FloodNet points at the north edge of the Bushwick Inlet site outline (read by eye from the map image, not measured).

## B. Proposals

Shared design frame (proposed). The "impact" is a future cluster planting at the two sites. Two kinds of comparison are available:

- BACI (before, after, control, impact): compare the planted patches with matched unplanted patches, before and after planting. Events that already happened can serve as trial runs with existing archives: the Marsha P. Johnson State Park renovation completed in summer 2022 and the CitiStorage demolition of January 2025 (dates from the group's R1 notes).
- Gradient: compare response along distance rings from seed sources (100, 250, 500, 1000 m) or along elevation above the tide line.

Controls must be matched on flood zone, edge type and land use. Control parcels have not been chosen; any named below are proposed.

### Proposal 1. Seed source density from the Street Tree Census

- Ecological mechanism: dispersal limitation and proximity to seed sources. Recruit richness at the case-study sites was capped by what grew in nearby woodland (group file, R3 and 4a notes).
- Proxy chain (with assumptions): street tree points with species and trunk diameter, filtered to fleshy-fruited, bird-dispersed species above a reproductive size, counted in rings around each planting patch, give an index of seed source density. Assumptions: a 2015 snapshot still describes the canopy; trunk diameter stands in for fruit crop (not tested); street trees only, so park interiors, yards and vacant lots are missing; the list of bird-dispersed species has to be built by the group from a flora (proposed).
- Dataset and owner (with URL): 2015 Street Tree Census, Tree Data, NYC Department of Parks and Recreation. Fields include spc_latin, tree_dbh, status, health, latitude, longitude. Verified: https://data.cityofnewyork.us/api/views/uvpi-gqnh.json . This layer is not yet in the group's layer list.
- Design (BACI or gradient; control; response variable): gradient. Predictor: count and summed basal area of bird-dispersed street trees within 100, 250, 500 and 1000 m of each patch. Response variable: seeds per trap and woody recruits per plot in the planted patches (from the add-on). Control: unplanted plots at matched ring values.
- Small add-on that would help: seed traps under perch trees and in the open (the Fresh Kills patch experiment used cloth traps under hackberries, group file); a one-day walk to add park and vacant-lot fruiting trees the census omits.
- Bias: census is of trees under NYC Parks jurisdiction on streets; volunteers recorded much of it, so species errors are possible (unverified rate); 2015 vintage.
- Privacy and terms of use: NYC Open Data terms of use; credit NYC Parks. Tree points carry street addresses of the nearest building; map at ring level, not address level.
- Feasibility rank: 1. One open download, no permission needed, and it measures the variable the case study found limiting.

### Proposal 2. Flooding as disturbance on the planted edge: FloodNet with the NOAA tide gauge

- Ecological mechanism: disturbance and microsite limitation. Tidal and stormwater flooding can kill seedlings or shift which species establish on the low edge.
- Proxy chain (with assumptions): FloodNet events at the nearest sensors (count, maximum depth, duration, and the "Tidally Influenced" flag) plus water level at The Battery give an estimated inundation frequency for a given ground elevation at the site. Assumptions: street depth at a pole tracks water reaching the planting edge (untested; the park edge is behind bulkhead, riprap or crib wall); The Battery tide applies to this reach of the East River with a time and height offset (not checked); snow readings are screened out.
- Dataset and owner (with URL): FloodNet sensor metadata and flood events, DEP on NYC Open Data, https://data.cityofnewyork.us/api/views/kb2e-tjy3.json and https://data.cityofnewyork.us/api/views/aq7i-eu5q.json ; NOAA CO-OPS station 8518750, The Battery, established 1920, with water level, water temperature, air temperature and barometric pressure sensors. Verified: https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/8518750.json?expand=details,sensors,products
- Design (BACI or gradient; control; response variable): gradient by elevation band within each site (low, middle, high above the tide line), crossed with planted and unplanted plots. Response variable: seedling survival and recruit count per plot per season, against events per season. A BACI reading is possible around single large events (plots flooded against plots not flooded, before and after).
- Small add-on that would help: one staff gauge or low-cost water level logger at the planted edge to tie street readings to bed level; surveyed spot elevations for each plot.
- Bias: sensors sit where streets flood and where a pole exists, not where plants are; the network near the sites dates from 2024 onward (group file), so the "before" record is short.
- Privacy and terms of use: NYC Open Data terms of use; NOAA data are US Government work in the public domain (group file). No personal data.
- Feasibility rank: 2. Open, minute-level data already mapped by the group; the missing link is one elevation tie at the site.

### Proposal 3. Bird visits as seed-disperser activity: iNaturalist and eBird

- Ecological mechanism: bird perching and seed rain. Clusters with perches above about 2 m should draw fruit-eating birds, which drop seeds.
- Proxy chain (with assumptions): records of fruit-eating bird species (list to be set by the group, proposed) per grid cell per season stand for disperser visits, which stand for seed rain. Assumptions: a record means a bird was present, not that it perched, fed or dropped seed; observer effort is the largest driver of counts and must be corrected; the 170 m grid cell is coarser than a cluster.
- Dataset and owner (with URL): iNaturalist, https://www.inaturalist.org/ ; group file totals for the study bbox, all years to 2026-12-12: 64,258 observations, 7,517 of birds, 38,772 of plants, held as a 30 x 30 grid of counts. eBird, Cornell Lab of Ornithology, https://ebird.org/ ; not yet used (needs a personal API key, group file). Newtown Creek Alliance keeps an iNaturalist project, verified: https://www.newtowncreekalliance.org/wildlife/
- Design (BACI or gradient; control; response variable): BACI. Impact cells: the planted patches. Control cells: matched waterfront park cells without new planting. Response variable: share of all bird records that are fruit-eating species (a ratio, to damp effort), or eBird detections per complete checklist, by season, before and after planting.
- Small add-on that would help: one acoustic recorder in a cluster and one at a control point, run in the fruiting season; a monthly fixed-point count by the group to calibrate the records.
- Bias: observer bias is strong: records follow paths, weekends, good weather, rare species and a few very active observers; a new planting may attract observers as well as birds, which would mimic an effect.
- Privacy and terms of use: iNaturalist records carry each observer's licence; keep counts only, credit iNaturalist contributors, keep requests near one per second (group file; the iNaturalist practice page returned 403 in this run, so the rate guidance is unverified here). eBird API terms require a personal key and non-commercial use with credit (group file; the terms page blocked automated fetch in this run, unverified here). Do not publish observer names. An acoustic recorder can capture speech: use bird-band filtering or automatic deletion of voice, post a sign, and get the park owner's permission.
- Feasibility rank: 3. Data exist and the grid is built; the result is only as good as the effort correction.

### Proposal 4. Patch greening from satellite: Sentinel-2 NDVI and WorldCover

- Ecological mechanism: positive feedback (nucleation): if clusters start woody spread, vegetated cover should expand outward over years.
- Proxy chain (with assumptions): summer NDVI per 10 m pixel, tracked by year, stands for vegetation cover; the area above a chosen NDVI threshold around each cluster stands for patch spread. Assumptions: a 10 m pixel is the size of one case-study plot (10 x 10 m), so single clusters are at the limit of detection; NDVI cannot tell planted stock, lawn, weeds and tree-of-heaven apart; tall buildings cast shadow on waterfront pixels.
- Dataset and owner (with URL): Sentinel-2 (European Union Copernicus programme, operated with ESA): four bands at 10 m (blue, green, red, near infrared), nominal 5 day revisit with two satellites, Sentinel-2A launched 2015. Verified: https://sentiwiki.copernicus.eu/web/s2-mission . ESA WorldCover: global land cover for 2020 and 2021 at 10 m from Sentinel-1 and Sentinel-2. Verified: https://esa-worldcover.org/en . Licence terms were not stated on either fetched page: unverified here, check before use.
- Design (BACI or gradient; control; response variable): BACI. Trial run on an event that already happened: Marsha P. Johnson State Park before and after the 2022 renovation, against a nearby park with no works in those years (control proposed, not chosen). Then the same for the planted clusters. Response variable: mean growing-season NDVI and count of pixels above threshold per patch per year.
- Small add-on that would help: a yearly drone or pole photo of each cluster, or a tape-measured canopy outline, to ground-truth what one pixel holds.
- Bias: cloud cover thins the record; mowing and irrigation change NDVI without any succession; WorldCover has only two years and is a baseline, not a time series.
- Privacy and terms of use: no personal data at 10 m. Credit Copernicus Sentinel data and ESA WorldCover; confirm licence wording on the providers' terms pages.
- Feasibility rank: 4. Free and retrospective to 2015, but pixel size is marginal for small clusters.

### Proposal 5. 311 reports as a disturbance and stewardship record

- Ecological mechanism: disturbance (dumping, dead or damaged trees, flooding, rodents as possible seed and seedling predators) acting on patches and on the seed sources around them.
- Proxy chain (with assumptions): reports per topic per block per year stand for disturbance pressure. Assumptions: a report measures a person who noticed and chose to call, not the event itself; rodent complaints as a stand-in for seed predation is the group's own untested idea (proposed).
- Dataset and owner (with URL): 311 Service Requests, NYC 311 and OTI, https://data.cityofnewyork.us/d/erm2-nwe9 . Group file for 2025 in the study bbox: 5,055 reports (illegal dumping 1,511; rodent 1,409; dead or damaged tree 1,324; flooding 575; sewer backup 236). Group counts: 4,975 in the map frame, 1,164 within 1000 m and 365 within 500 m of the sites.
- Design (BACI or gradient; control; response variable): gradient across street segments around the sites, and BACI around park openings. Response variable: recruit survival in plots (from field counts) against dead-tree and dumping reports within 250 m; or the reports themselves as a response to a new planting (do reports of dumping fall next to a tended patch: proposed question).
- Small add-on that would help: a twice-yearly walk of the same blocks to count dumped material and dead trees directly, to estimate how many events each report stands for.
- Bias: reporting follows who lives nearby, language, trust in the City and app use; parks are reported through other channels, so park interiors are under-counted; new residents after the 2005 rezoning may report more (unverified).
- Privacy and terms of use: NYC Open Data terms of use. Records are tied to addresses: aggregate to block or ring, never map single complaints beside homes, keep only date, type and location as the group already does.
- Feasibility rank: 5. Already downloaded and mapped; the proxy is the weakest link.

### Proposal 6. Salinity and temperature at the water's edge: DEP Harbor Survey

- Ecological mechanism: microsite limitation on the edge: salt and inundation filter which planted and recruited species survive in the low zone.
- Proxy chain (with assumptions): surface salinity at the nearest harbor stations stands for the salt in water that reaches edge plantings in a flood. Assumptions: mid-channel samples describe water at the bulkhead (untested); soil salinity follows flood water salinity (untested); sampling is periodic, so storm peaks are missed.
- Dataset and owner (with URL): Harbor Water Quality, NYC DEP: top and bottom salinity (psu), temperature, dissolved oxygen, enterococci, Secchi depth. Verified: https://data.cityofnewyork.us/api/views/5uug-f49n.json . Group file: 2 stations in the study bbox, 210 samples, last sample 2025-12-16. The Battery tide gauge lists no conductivity sensor (verified, same NOAA URL as Proposal 2), so salinity has to come from the Harbor Survey. Newtown Creek Alliance with LaGuardia Community College has sampled bacteria and oxygen in the creek since 2016; salinity is not listed on that page. Verified: https://www.newtowncreekalliance.org/water-quality-sampling/
- Design (BACI or gradient; control; response variable): gradient by elevation band at each site, the same plots as Proposal 2. Response variable: survival by species in the low band against seasonal mean and maximum salinity. This sets the species list for edge clusters more than it tests nucleation.
- Small add-on that would help: one conductivity logger in the inlet, or soil conductivity readings in the lowest plots after each recorded flood.
- Bias: stations are placed for harbor water quality, not for shore habitat; fair-weather sampling.
- Privacy and terms of use: NYC Open Data terms of use; credit DEP. No personal data.
- Feasibility rank: 6. Open and simple, but two stations and periodic samples give a coarse signal.

### Proposal 7. Public NYC DOT traffic cameras for phenology, snow and flooding (aggregate only)

- Ecological mechanism: phenology and disturbance timing: date of canopy leaf-out and leaf fall of street and park trees (when perches gain cover and when fruit is exposed), days of snow cover, and visible street flooding.
- Proxy chain (with assumptions): a fixed region of each still image that holds only tree canopy gives a daily greenness value (green share of pixel colour, the measure used by the PhenoCam Network); the date that value rises marks leaf-out. A region of pavement gives snow or standing water presence. Assumptions: the camera view stays fixed (DOT staff may reposition cameras, verified on the DOT page); image quality, night and glare are handled by using midday frames only; a canopy region free of people and vehicles can be found in the one nearby view.
- Dataset and owner (with URL): NYC DOT Traffic Management Center cameras, public list at https://webcams.nyctmc.org/ . DOT states its cameras "do not record any footage" and offer "frequently updated still images". Verified: https://www.nyc.gov/html/dot/html/motorist/atis.shtml . So there is no archive: a record exists only from the day the group starts saving derived values. Group counts: 71 cameras in the map frame, 5 within 1000 m, 1 within 500 m of the sites. Method reference: PhenoCam Network, Northern Arizona University, canopy greenness from repeat photos uploaded every half hour. Verified: https://phenocam.nau.edu/webcam/about/
- Design (BACI or gradient; control; response variable): gradient along the camera set from waterfront to inland. Response variable: leaf-out date, leaf-fall date and snow days per camera per year. Used as a covariate for the bird and seed data, not as a test of nucleation.
- Small add-on that would help: one phenocam (a fixed time-lapse camera) inside a site, aimed at the planted cluster canopy only, which removes the need for street cameras.
- Bias: cameras sit on major traffic routes, so they show street trees on arterials, not park plantings; views change without notice; outages.
- Privacy and terms of use: aggregate only. Compute and keep numbers for canopy, snow and water regions; do not store, publish or redistribute frames. Never people, faces, licence plates, vehicles or any tracking of movement, and no regions that include sidewalks, doors or windows. The webcams page states no open licence (group file; the page returned only its title in this run), so ask NYC DOT before any automated collection. NYPD camera networks are not public data and are out of scope; they are not used in any form.
- Feasibility rank: 7. Public and free, but one camera within 500 m, no archive, no stated licence and a strict privacy screen.

### Proposal 8. Shoreline habitat context: Newtown Creek Alliance and Billion Oyster Project surveys

- Ecological mechanism: integration with the larger landscape: condition of the intertidal edge next to the plantings (oysters, mussels, marsh) as the lower end of a tidal-to-upland sequence.
- Proxy chain (with assumptions): presence and counts from shoreline surveys stand for the habitat quality of the hard edge. Assumptions: surveys in Newtown Creek describe the East River inlet shore (weak; different water body); one survey visit is a baseline, not a trend.
- Dataset and owner (with URL): Newtown Creek Alliance wild oyster survey, public ArcGIS layer: 53 points, one visit, live oysters counted sum 0 (group file), https://newtowncreek.maps.arcgis.com/apps/instant/basic/index.html?appid=a35a15064afc4bda931ba7bf14d3b1bc . NCA working wildlife list and iNaturalist project, verified: https://www.newtowncreekalliance.org/wildlife/ . Billion Oyster Project: one restoration site in the study bbox (group file, layer modified 2021), https://www.arcgis.com/home/item.html?id=f467b9af59294044b2fd34dd848fc1b2 ; the organisation says it will "design, permit, build, and monitor oyster reefs" and offers reef and monitoring data on its research page. Verified: https://www.billionoysterproject.org/
- Design (BACI or gradient; control; response variable): gradient, descriptive only. Response variable: presence and count of intertidal species along the site shoreline against the creek survey points. No control is available.
- Small add-on that would help: ask both organisations whether a survey point or a monitoring station can be added at Bushwick Inlet; a low-tide photo transect of the inlet edge by the group.
- Bias: sites chosen by the organisations for access and restoration aims; volunteer effort varies.
- Privacy and terms of use: both layers are public ArcGIS Online items with no licence stated (group file): credit the organisations and ask before republishing. No personal data.
- Feasibility rank: 8. Group counts show no biodiversity survey point within 1000 m of the sites, so this needs a partner before it yields site data.

## C. Ranked summary

| Rank | Proposal | Mechanism | Data (owner) | Add-on | Feasibility note |
|---|---|---|---|---|---|
| 1 | Seed source density | Dispersal limitation, proximity to sources | 2015 Street Tree Census (NYC Parks) | Seed traps; walk to add park trees | One open download; matches the limiting factor in the case study |
| 2 | Flooding on the planted edge | Disturbance, microsite | FloodNet (DEP, NYU, CUNY); NOAA The Battery | Staff gauge or level logger; plot elevations | Open, frequent; needs one elevation tie |
| 3 | Bird visits | Perching and seed rain | iNaturalist; eBird (Cornell Lab) | One acoustic recorder; fixed-point counts | Data exist; observer effort must be corrected |
| 4 | Patch greening | Nucleation feedback | Sentinel-2 (Copernicus); WorldCover (ESA) | Yearly canopy photo or outline | Free, back to 2015; 10 m pixel is marginal |
| 5 | 311 disturbance record | Disturbance, stewardship | 311 Service Requests (NYC 311, OTI) | Twice-yearly block walk | In hand; measures reporting, not events |
| 6 | Edge salinity | Microsite filter | Harbor Water Quality (DEP) | Conductivity logger | Two stations, periodic samples |
| 7 | Traffic camera phenology | Phenology, snow, flooding | NYC DOT cameras (public); never NYPD | One phenocam in the site | No archive, no stated licence, one camera within 500 m |
| 8 | Shoreline surveys | Landscape integration | Newtown Creek Alliance; Billion Oyster Project | Ask for a survey point at the inlet | No survey point within 1000 m |

Ranks are the judgement of this lane (proposed), based on access, licence, distance to the sites and length of record.

## D. History: sensors that answered questions nobody asked

Only items checked against a fetched page are listed. Several rest on an encyclopedia page that cites the primary work; that is stated in each line.

1. 1854, London. John Snow compared cholera deaths between households served by two water companies, a split the residents had not chosen. His 1855 book says "no experiment could have been devised which would more thoroughly test" the effect of water supply. Source: encyclopedia page quoting Snow 1855, https://en.wikipedia.org/wiki/1854_Broad_Street_cholera_outbreak
2. 1852 to 1858, Concord, Massachusetts. Henry David Thoreau's flowering notes were reused by Miller-Rushing and Primack (2008, Ecology 89(2): 332 to 341): 43 common species now flower seven days earlier on average; Concord warmed 2.4 C from 1852 to 2006. Source: bibliographic record with abstract, https://agris.fao.org/search/en/records/65df08fe0f3e94b9e5d43733
3. Harvard College Observatory glass plates. Over 550,000 plates taken for other purposes over more than a century were digitized as DASCH (completed 2024) to study the whole sky on 100 year timescales. The start year in the outline (1885) was not on the fetched page and is left out. Source: https://dasch.cfa.harvard.edu/
4. 1900 onward. The Christmas Bird Count began on Christmas Day 1900 (27 birders, 25 counts) as an alternative to a holiday hunt; its record is now used to track population change and to project climate-driven range loss. Source: https://www.audubon.org/community-science/christmas-bird-count/history-christmas-bird-count
5. 1940s to 1958. Unexplained radar echoes called "angels" were noticed in the 1940s; in 1958 W. G. Harper published in the Proceedings of the Royal Society that they were birds on migration. Source: encyclopedia page citing Harper 1958, https://en.wikipedia.org/wiki/Radar_angels . Today the BirdCast project (Cornell Lab of Ornithology with university partners) uses weather surveillance radar to study and forecast migration. Source: https://birdcast.org/about/
6. 1989 onward. A Woods Hole team used the US Navy's submarine-listening hydrophone network (SOSUS) to follow one whale with a 52 hertz call, first detected in 1989, over 12 years. Source: Oceanus article by Lonny Lippsett, 5 April 2005, https://www.whoi.edu/oceanus/feature/a-lone-voice-crying-in-the-watery-wilderness/
7. 2020. Seismometers built for earthquakes recorded the drop in human activity during COVID-19 lockdowns: "Global quieting of high-frequency seismic noise due to COVID-19 pandemic lockdown measures", Science 369(6509): 1338 to 1343. Source: encyclopedia page citing the paper (the journal page returned 403), https://en.wikipedia.org/wiki/Seismic_noise . The outline credits "Lecocq et al."; the fetched citation lists Lecocq as first author only.

Cut from the outline as not verified in this run:

- Ratcliffe 1967, museum eggs and DDT: only the citation was confirmed (Nature 215: 208 to 210, "Decrease in eggshell weight in certain birds of prey"); the journal page needed a login, and the use of museum eggs and the DDT link were not read.
- MIT Senseable City Lab, Real Time Rome: the year 2006 and the Venice Biennale were confirmed on an encyclopedia page, but the use of phone network data was not; the lab's own page failed (certificate error).
- 311 records as neighborhood measures (Boston, NYC, 2010s): no fetched page supported it.
- Treepedia: use of Google Street View images was confirmed on an encyclopedia page; the year 2015 was not.
- Also unverified and not used: the names and dates in the outline's "what it is called" and "method" sections (Diamond 1986; Sampson; O'Brien 2018; Green 1979; Stewart-Oaten et al. 1986; Grove). Felson and Pickett 2005 is in the group's R3 notes as read in full.

## E. Sources

Web pages fetched on 2026-12-12

| URL | Supports |
|---|---|
| https://www.floodnet.nyc/ | FloodNet self-description, team, partner list, suggestion form, data links, snow caveat |
| https://www.floodnet.nyc/about | Academic units, agency partners, 2018 to 2024 history, 500 sensor commission, 250 sensors in 2024 |
| https://www.floodnet.nyc/methodology | Ultrasonic range finder, low-cost components, one minute readings, cellular link, site selection inputs |
| https://www.floodnet.nyc/community-engagement | Office hours with Waterfront Alliance, workshop series, engagement aims |
| https://eos.org/research-spotlights/alerting-communities-to-hyperlocalized-urban-flooding | About USD 200 per sensor, solar power, accuracy, 87 sensors and 360 events to May 2023 (byline Sarah Derouin, 9 May 2024) |
| https://engineering.nyu.edu/news/floodnet-hyperlocal-flood-sensors-support-real-time-flood-monitoring-flood-response-and-urban | Solar panel, battery, LoRa, open design files on GitHub, pilot of seven sensors (6 Oct 2021) |
| https://repository.library.noaa.gov/view/noaa/68675 | Mydlarz et al. 2024 citation and abstract points |
| https://data.cityofnewyork.us/api/views/kb2e-tjy3.json | FloodNet sensor metadata: publisher DEP, fields including Tidally Influenced |
| https://data.cityofnewyork.us/api/views/aq7i-eu5q.json | FloodNet flood events: fields, event definition |
| https://data.cityofnewyork.us/api/views/uvpi-gqnh.json | 2015 Street Tree Census: owner and fields |
| https://data.cityofnewyork.us/api/views/5uug-f49n.json | Harbor Water Quality: owner and fields (salinity, temperature, oxygen, enterococci, Secchi) |
| https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/8518750.json?expand=details,sensors,products | The Battery: established 1920, sensors listed, no conductivity |
| https://www.nyc.gov/html/dot/html/motorist/atis.shtml | DOT cameras do not record footage; still images; cameras may be repositioned |
| https://phenocam.nau.edu/webcam/about/ | PhenoCam method: canopy greenness from repeat photos, half-hourly images |
| https://sentiwiki.copernicus.eu/web/s2-mission | Sentinel-2: 10 m bands, 5 day revisit, 2015 launch |
| https://esa-worldcover.org/en | WorldCover: 2020 and 2021, 10 m, Sentinel-1 and Sentinel-2 |
| https://www.newtowncreekalliance.org/water-quality-sampling/ | NCA sampling since 2016 with LaGuardia Community College: bacteria and oxygen |
| https://www.newtowncreekalliance.org/wildlife/ | NCA working wildlife list and iNaturalist project |
| https://www.billionoysterproject.org/ | BOP monitoring statement and public research data |
| https://en.wikipedia.org/wiki/1854_Broad_Street_cholera_outbreak | Snow, two water companies, quote from Snow 1855 (secondary) |
| https://agris.fao.org/search/en/records/65df08fe0f3e94b9e5d43733 | Miller-Rushing and Primack 2008 citation and abstract |
| https://dasch.cfa.harvard.edu/ | DASCH: over 550,000 plates, completed 2024 |
| https://www.audubon.org/community-science/christmas-bird-count/history-christmas-bird-count | Christmas Bird Count: 1900, first count, later uses |
| https://en.wikipedia.org/wiki/Radar_angels | Radar angels, Harper 1958 (secondary) |
| https://birdcast.org/about/ | BirdCast partners and use of weather radar |
| https://www.whoi.edu/oceanus/feature/a-lone-voice-crying-in-the-watery-wilderness/ | SOSUS used to track a 52 hertz whale (byline Lonny Lippsett, 5 April 2005) |
| https://en.wikipedia.org/wiki/Seismic_noise | Citation of the 2020 Science paper on lockdown seismic quieting (secondary) |
| https://en.wikipedia.org/wiki/Derek_Ratcliffe | Ratcliffe 1967 citation only (item cut) |
| https://en.wikipedia.org/wiki/MIT_Senseable_City_Lab | Real Time Rome 2006 at Venice Biennale; Treepedia uses Street View (items cut) |
| https://en.wikipedia.org/wiki/SOSUS | Background only: NOAA access in October 1990 for seismic monitoring; not used in the text |

URLs named in the text but not opened in this run (taken from the group's inventory): https://webcams.nyctmc.org/ (returned only a title), https://dataviz.floodnet.nyc/ , https://data.cityofnewyork.us/d/erm2-nwe9 , https://www.inaturalist.org/ , https://ebird.org/ , the two ArcGIS items for the NCA and BOP layers.

Fetches that failed or gave nothing usable: science.org (403), nature.com (login redirect), esajournals.onlinelibrary.wiley.com (403), pubmed (cookie wall), senseable.mit.edu (certificate rejected, two pages), ebird.org API terms and birds.cornell.edu terms (blocked or 403), inaturalist.org API practices page (403), hup.harvard.edu (empty), the NYPD public information page tried (404), the City slide deck PDF on FloodNet (binary, unread), tidesandcurrents station home page (generic content), Boston Area Research Initiative home page (no 311 content), one NCA oyster URL guess (404).

Group files read (all in the lane folder)

| File | Supports |
|---|---|
| 08_docs/ett3-A4_found-instruments_notes_v01.md | Outline, candidate list, history items to check |
| 06_gis/ett3-A4_sensor-inventory_v02.csv | Networks, owners, counts, licences, access |
| 06_gis/ett3-A4_r2_notes_v02.md | Layer notes, iNaturalist totals, FloodNet event trace, terms of use notes |
| 06_gis/ett3-A4_layers_r2_v02.csv | Layer sources and licences |
| 05_site-nbk/research_v02/ett3-A4_map3-counts_v02.csv | Counts in frame, within 1000 m and 500 m |
| 06_gis/maps_v02/ett3-A4_map3_sensors_pro_v02.png, ett3-A4_map2_floodnet_pro_v02.png | Positions read by eye |
| 02_4a_case-study/research/ett3-A4_4a_notes_v01.md, ett3-A4_r3_notes_v02.md | Dispersal distances, perch height, rings, gap rule, case-study results |
| 05_site-nbk/research_v02/ett3-A4_r1_notes_v02.md | Site history dates (2022 renovation, January 2025 demolition) |

## F. Run notes

- Instructions found inside web pages: none. No fetched page asked the reader or an automated agent to do anything. One URL guess (an encyclopedia page titled FloodNet) turned out to be an unrelated topic and was not used.
- Quotes were returned by a summarising fetch tool; check each against the live page before printing.
- Only this file was written. No other file was edited. No server or background process was started.
- Close check: file scanned for secrets, for the owner's name and email patterns, and for em and en dashes.
- SAFETY: PASS
