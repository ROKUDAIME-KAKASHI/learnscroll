# Script visual audit

Every scene of every episode, the visual direction from the script, and the animation it gets.

## Summary

- Scenes audited: **595**
- Text-only scenes: **0**
- Problems: **0**

| animation | scenes |
|---|---|
| compare | 63 |
| end_card | 61 |
| dynamic_scene | 58 |
| flow_chain | 48 |
| gauge | 33 |
| line_graph | 28 |
| space | 26 |
| layers | 24 |
| bars | 22 |
| artwork | 21 |
| morph | 17 |
| equation | 16 |
| grid | 16 |
| particle_field | 12 |
| map_pin | 12 |
| impact | 11 |
| timeline_scale | 11 |
| waves | 10 |
| lock_key | 10 |
| icon_burst | 10 |
| network | 7 |
| scale_ruler | 6 |
| piston_cycle | 5 |
| gears | 5 |
| vehicle_run | 4 |
| black_hole_lens | 4 |
| crowd | 4 |
| spiral | 4 |
| doors | 4 |
| brake_thermal | 3 |
| battery_charge | 3 |
| redshift_stretch | 3 |
| data_packet_route | 3 |
| turbo_spool | 2 |
| prism_spectrum | 2 |
| telescope_mirror | 2 |
| empty_wall | 2 |
| cubist_fracture | 2 |
| tire_contact | 1 |
| tire_grip | 1 |
| crumple_impact | 1 |
| differential_turn | 1 |
| aerodynamic_drag | 1 |
| gravity_altitude | 1 |
| zero_g_float | 1 |
| free_fall_box | 1 |
| newton_cannon | 1 |
| planet_atmosphere | 1 |
| venturi_airflow | 1 |
| active_suspension | 1 |
| gravity_slingshot | 1 |
| rocket_gravity_turn | 1 |
| pulsar_spin | 1 |
| lagrange_points | 1 |
| ion_thruster | 1 |
| pendulum_oscillate | 1 |
| eclipse_transit | 1 |
| guernica_monochrome | 1 |
| guernica_eye_bulb | 1 |

## cars_space_scripts.md (32 episodes)

### clip-cars-1: Why F1 Tires Have No Tread

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Mirror-smooth F1 slick tire vs. a grooved street tire, the slick's grip bar filling to `100%`. | **compare** |
| 2 | 4-9s | Split screen comparing a grooved street tire in rain vs. a bald tire warning icon. | **particle_field** (rain) |
| 3 | 9-14s | Animated footprint overlay showing grooved tire contact area (~70%) vs. slick (~100%). | **tire_contact** |
| 4 | 14-23s | Top-down slow-motion graphic of water channeling out through street-tire sipes. | **flow_chain** |
| 5 | 23-29s | Thermal camera view of an F1 slick deforming into microscopic asphalt pores. | **tire_grip** |
| 6 | 29-34s | Quick pit-stop swap to wet-weather intermediates as rain droplets hit the lens. | **dynamic_scene** |
| 7 | 34-38s | Bold summary card with transition arrow to Episode 2. | **end_card** |

### clip-cars-2: How Crumple Zones Save Lives

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Side-by-side crash test animation: 1959 rigid sedan vs. modern crumple-zone sedan. | **compare** |
| 2 | 4-9s | Folded front fender vs. an intact fender, a repair-cost counter climbing beside the bent metal. | **gauge** (timer) |
| 3 | 9-14s | Slow-motion wireframe of longitudinal crash rails accordion-folding. | **crumple_impact** |
| 4 | 14-23s | Force-vs-time graph comparing a sharp spike (rigid) vs. a wide, low curve (crumple zone). | **line_graph** |
| 5 | 23-29s | Energy-absorption heat map flowing through the front frame and stopping at the A-pillar. | **flow_chain** |
| 6 | 29-34s | Exploded cross-section: front crumple zone + rigid safety cage + rear crumple zone, the cage glowing green while the bumper compresses. | **layers** |
| 7 | 34-38s | Clean end card with transition to Episode 3. | **end_card** |

### clip-cars-3: Why Turbochargers Use Exhaust Gas

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Scale comparison: compact 1.5L inline-4 glowing beside a bulky V6 silhouette. | **bars** |
| 2 | 4-9s | Animated red exhaust pulse exiting a tailpipe into thin air. | **flow_chain** |
| 3 | 9-14s | Cutaway of a snail-shaped turbo housing sliding onto the exhaust manifold. | **turbo_spool** |
| 4 | 14-23s | Color-coded cutaway: red exhaust spinning turbine wheel -> shared shaft -> blue compressor wheel. | **layers** |
| 5 | 23-29s | Dense blue oxygen molecules packing into a combustion cylinder and igniting cleanly. | **piston_cycle** |
| 6 | 29-34s | Boost gauge needle sweeping up during a highway merge. | **gauge** (dial) |
| 7 | 34-38s | Transition card to Episode 4. | **end_card** |

### clip-cars-4: How a Differential Lets Wheels Spin at Different Speeds

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Top-down animation of a solid-axle go-kart hopping and scrubbing through a tight corner. | **differential_turn** |
| 2 | 4-9s | Overhead stadium track showing inner lane (short arc) vs. outer lane (long arc). | **compare** |
| 3 | 9-14s | Zoom into the rear axle housing opening like a blueprint. | **gears** |
| 4 | 14-23s | 3D exploded view of ring gear, carrier, spider gears, and left/right axle side gears. | **layers** |
| 5 | 23-29s | Animation switching from straight driving (spider gears locked) to cornering (spider gears orbiting). | **space** (orbits) |
| 6 | 29-34s | Car gliding smoothly into a tight parking spot, followed by a quick ice-patch spin warning. | **dynamic_scene** |
| 7 | 34-38s | Next-episode teaser card. | **end_card** |

### clip-cars-5: Why Electric Cars Have Instant Torque

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Drag-strip launch: silent EV pulling ahead of a V8 coupe in the first 30 meters. | **vehicle_run** |
| 2 | 4-9s | Tachometer needle climbing slowly from 1,000 to 5,000 RPM with gear-shift dips. | **gauge** (dial) |
| 3 | 9-14s | Split torque-curve chart: arched gas curve vs. flat-top EV wall of torque. | **line_graph** |
| 4 | 14-23s | Four-stroke cylinder cycle: intake -> compression -> power -> exhaust, torque arriving late at low RPM. | **piston_cycle** |
| 5 | 23-29s | Glowing stator coils spin the magnetic rotor at `0 RPM` while a torque gauge needle jumps straight to max. | **gauge** (dial) |
| 6 | 29-34s | Single-speed reduction gear contrasted with an 8-speed automatic gearbox. | **compare** |
| 7 | 34-38s | Next-episode card. | **end_card** |

### clip-cars-6: How ABS Prevents Skidding

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Foot slams the brake pedal; a pulse races wheel-speed sensor -> ABS computer -> brake caliper. | **brake_thermal** |
| 2 | 4-9s | Wet-road POV with subtle pedal vibration animation. | **waves** (travel) |
| 3 | 9-14s | Two cars braking side-by-side: locked wheels sliding straight into cones vs. ABS steering around. | **compare** |
| 4 | 14-23s | Macro view of a locked tire skimming on a thin water film. | **dynamic_scene** |
| 5 | 23-29s | Caliper-pressure graph oscillating as ABS valves open and close dozens of times per second. | **line_graph** |
| 6 | 29-34s | Driver smoothly swerving around a hazard while braking hard. | **vehicle_run** |
| 7 | 34-38s | Bold driver tip callout + next-episode link. | **end_card** |

### clip-cars-7: Why Formula 1 Cars Could Drive Upside Down

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Air streaming over an F1 car driving upside-down on a tunnel ceiling, downforce pinning it in place. | **flow_chain** |
| 2 | 4-9s | Airfoil cross-section lifting an airliner wing upward. | **layers** |
| 3 | 9-14s | Airfoil flips 180 degrees with downward force arrows. | **flow_chain** |
| 4 | 14-23s | Airflow streamlines rushing under the floor tunnels, air accelerating into deep-blue low-pressure zones. | **particle_field** (air) |
| 5 | 23-29s | Scale readout crossing 1:1 downforce-to-weight ratio above 160 km/h. | **gauge** (dial) |
| 6 | 29-34s | F1 car whipping through a high-speed chicane at 4G+ lateral load. | **vehicle_run** |
| 7 | 34-38s | End card to Episode 8. | **end_card** |

### clip-cars-8: Why Car Windshields Don't Shatter into Shards

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Slow-motion pebble impact creating a clean star-crack on a windshield. | **impact** (hit) |
| 2 | 4-9s | Side window shattering into harmless pebble cubes. | **dynamic_scene** |
| 3 | 9-14s | Diagram highlighting windshield (blue) vs. side glass (amber) on a sedan. | **compare** |
| 4 | 14-23s | Exploded cross-section: Outer Glass + Clear PVB Layer + Inner Glass. | **layers** |
| 5 | 23-29s | Flexing animation showing PVB stretching like a safety net under impact. | **impact** (hit) |
| 6 | 29-34s | Window-breaker impact: the tempered side pane shatters into harmless pebble cubes. | **dynamic_scene** |
| 7 | 34-38s | Transition card to Episode 9. | **end_card** |

### clip-cars-9: How Regenerative Braking Recharges Batteries

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Thermal view of glowing red friction brake rotors dissipating heat waves. | **brake_thermal** |
| 2 | 4-9s | Mountain switchback descent graphic with heat icons rising. | **particle_field** (heat) |
| 3 | 9-14s | EV powertrain diagram showing energy arrows reversing direction. | **flow_chain** |
| 4 | 14-23s | Battery -> Motor (accelerating) flipping to Wheels -> Motor -> Battery (slowing down). | **dynamic_scene** |
| 5 | 23-29s | Green current pulses flowing into battery cells as speed drops. | **battery_charge** |
| 6 | 29-34s | EV dashboard range counter ticking up by +2% on a long downhill stretch. | **gauge** (timer) |
| 7 | 34-38s | Next-episode card. | **end_card** |

### clip-cars-10: Why Aerodynamics Beats Raw Horsepower at High Speed

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Speedometer jumping from 100 km/h to 200 km/h while a horsepower bar shoots up 8x. | **gauge** (dial) |
| 2 | 4-9s | Stylized hand outside a car window bending back as wind-streamlines intensify. | **flow_chain** |
| 3 | 9-14s | Wind-tunnel smoke stream hitting a boxy SUV vs. a sleek teardrop body. | **compare** |
| 4 | 14-23s | Visual equation overlay: `Drag Force ∝ v²` with air particles hitting a windshield. | **aerodynamic_drag** |
| 5 | 23-29s | Equation expands to `Power = Force × v ∝ v³` (`2³ = 8x`). | **equation** |
| 6 | 29-34s | Wind-tunnel air flowing smoothly over flush door handles, aero wheel covers and a teardrop tail. | **particle_field** (air) |
| 7 | 34-38s | Rocket-launch transition to the Space & Astronomy series. | **end_card** |

### clip-space-1: Why Astronauts Float (Free Fall, Not Zero Gravity)

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Astronaut floating inside the ISS cupola with Earth glowing below. | **space** (orbits) |
| 2 | 4-9s | Gravity meter comparing Surface (`100%`) vs. 400 km ISS Orbit (`~89%`). | **gravity_altitude** |
| 3 | 9-14s | Question mark over a floating water droplet inside the cabin. | **zero_g_float** |
| 4 | 14-23s | Cutaway animation of a person floating inside a freely falling elevator. | **free_fall_box** |
| 5 | 23-29s | Newton’s cannonball orbital animation: ISS moving sideways at 28,000 km/h, curving around Earth’s horizon. | **newton_cannon** |
| 6 | 29-34s | Constellation of satellites and the Moon tracing circular orbital arcs. | **space** (orbits) |
| 7 | 34-38s | Transition card to Episode 12. | **end_card** |

### clip-space-2: Why Venus Is Hotter Than Mercury

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Solar system line-up highlighting Mercury (1st) and glowing orange Venus (2nd). | **space** (solar) |
| 2 | 4-9s | Campfire warmth graphic vs. planetary orbit rings. | **compare** |
| 3 | 9-14s | Thermometer on Venus climbing past 465°C beside a melting lead droplet icon. | **gauge** (thermo) |
| 4 | 14-23s | Mercury rotating into night with infrared heat arrows escaping freely into black space. | **flow_chain** |
| 5 | 23-29s | Venus’s thick CO₂ cloud deck trapping bouncing infrared arrows inside. | **space** (solar) |
| 6 | 29-34s | Side-by-side atmospheric thickness bar: Earth vs. Venus (~92x surface pressure). | **bars** |
| 7 | 34-38s | Next-episode card. | **end_card** |

### clip-space-3: How GPS Satellites Need Einstein's Relativity

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Smartphone navigation map zooming out into orbit to reveal four GPS satellites. | **map_pin** (drop) |
| 2 | 4-9s | Blue GPS dot snapping cleanly onto a city street corner. | **dynamic_scene** |
| 3 | 9-14s | Stylized atomic clock face warping slightly in curved spacetime grid. | **gauge** (timer) |
| 4 | 14-23s | Split ticker: Speed (-7 µs/day) vs. Weaker Gravity (+45 µs/day). | **compare** |
| 5 | 23-29s | Net `+38 µs/day` flash, followed by a map pin drifting 11 km off-course. | **impact** (burst) |
| 6 | 29-34s | Pin snapping back to the exact curb as relativistic clock tuning activates. | **gauge** (timer) |
| 7 | 34-38s | Next-episode card. | **end_card** |

### clip-space-4: Why a Day on Venus Is Longer Than Its Year

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Calendar page flipping past "1 Year" while a Venusian clock hand barely moves. | **gauge** (timer) |
| 2 | 4-9s | Earth spinning briskly along its blue orbital path. | **space** (orbits) |
| 3 | 9-14s | Venus orbiting smoothly while its axis arrow spins opposite to almost every other planet. | **flow_chain** |
| 4 | 14-23s | Orbit counter reaching `225 Earth days` before the rotation counter hits `100%`. | **bars** |
| 5 | 23-29s | Rotation counter finishing at `243 Earth days`, with a compass showing sunrise in the West. | **gauge** (timer) |
| 6 | 29-34s | Brief animation of an ancient protoplanet glancing collision slowing Venus’s spin. | **impact** (hit) |
| 7 | 34-38s | Next-episode card. | **end_card** |

### clip-space-5: What Happens at a Black Hole Event Horizon

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Glowing orange accretion disk framing the pitch-black shadow of a black hole. | **black_hole_lens** |
| 2 | 4-9s | Rocket launch leaving Earth at `11.2 km/s` vs. light beam bending back near a black hole. | **compare** |
| 3 | 9-14s | 3D spacetime funnel plunging steeply downward. | **space** (spacetime) |
| 4 | 14-23s | Dotted circular boundary labeled `Event Horizon (v_escape = c)`. | **equation** |
| 5 | 23-29s | Split view: distant observer sees clock slowing and redshifting; infalling view sees light cones tilting inward. | **redshift_stretch** |
| 6 | 29-34s | Real Event Horizon Telescope ring image of M87* / Sagittarius A*. | **black_hole_lens** |
| 7 | 34-38s | Next-episode card. | **end_card** |

### clip-space-6: Why Stars Twinkle (Atmosphere, Not Stars)

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Night sky time-lapse showing twinkling stars above a dark mountain ridge. | **space** (sky) |
| 2 | 4-9s | Label pointers comparing a flickering star vs. steady Jupiter. | **compare** |
| 3 | 9-14s | Zooming into a single beam of starlight hitting Earth’s atmosphere. | **flow_chain** |
| 4 | 14-23s | Single thin ray bending erratically through swirling warm/cold air cells. | **particle_field** (air) |
| 5 | 23-29s | Side-by-side: single ray (star) wobbling vs. bundle of rays (planet disk) staying centered. | **compare** |
| 6 | 29-34s | Hubble/Webb orbiting high above Earth’s blue atmospheric haze, snapping crisp galaxies. | **space** (orbits) |
| 7 | 34-38s | Next-episode card. | **end_card** |

### clip-space-7: How Voyager 1 Still Talks from Interstellar Space

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Iconic Voyager 1 spacecraft drifting through deep interstellar starlight. | **space** (orbits) |
| 2 | 4-9s | Quick visual contrast: backyard Wi-Fi bars vs. `24+ Billion km` distance scale. | **compare** |
| 3 | 9-14s | Close-up of Voyager’s glowing RTG plutonium canisters and high-gain dish. | **space** (orbits) |
| 4 | 14-23s | Narrow radio beam firing from the 3.7m dish across the outer solar system. | **waves** (travel) |
| 5 | 23-29s | Signal travel timer ticking `22+ hours` at light speed, arriving as an ultra-faint pulse. | **gauge** (timer) |
| 6 | 29-34s | Massive 70-meter Deep Space Network dishes in Goldstone/Madrid/Canberra locking onto the signal. | **dynamic_scene** |
| 7 | 34-38s | Next-episode card. | **end_card** |

### clip-space-8: Why Space Is Silent

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Dramatic silent flash of a distant explosion in deep space with audio muted. | **impact** (burst) |
| 2 | 4-9s | Air molecules bumping like dominoes from clapping hands to an eardrum. | **waves** (travel) |
| 3 | 9-14s | Domino chain abruptly ending at the edge of Earth’s atmosphere. | **space** (orbits) |
| 4 | 14-23s | Speaker cone vibrating inside a vacuum bell jar—waveforms disappearing as air is pumped out. | **particle_field** (air) |
| 5 | 23-29s | Astronaut helmet visor reflecting a silent supernova flash. | **impact** (burst) |
| 6 | 29-34s | Electromagnetic sine waves traveling effortlessly between two EVA astronauts. | **flow_chain** |
| 7 | 34-38s | Next-episode card. | **end_card** |

### clip-space-9: Why Mars Sunsets Are Blue

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Split horizon: warm orange Earth sunset vs. cool steel-blue Mars sunset. | **compare** |
| 2 | 4-9s | Mars midday panoramic view with butterscotch-pink dusty sky. | **space** (orbits) |
| 3 | 9-14s | Sunlight prism splitting into red and blue rays entering two atmospheres. | **prism_spectrum** |
| 4 | 14-23s | Earth Rayleigh scattering: tiny gas molecules bouncing blue sideways, passing red straight through. | **particle_field** (molecules) |
| 5 | 23-29s | Mars Mie/dust scattering: fine iron-oxide grains channeling blue light forward around the solar disk. | **planet_atmosphere** |
| 6 | 29-34s | Blue glow around the setting sun vs. the butterscotch daytime Mars sky, a rover silhouette below. | **compare** |
| 7 | 34-38s | Next-episode card. | **end_card** |

### clip-space-10: How JWST Sees Back in Time

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Hexagonal gold mirror segments of JWST unfolding against deep starfields. | **telescope_mirror** |
| 2 | 4-9s | Light pulse traveling from Sun to Earth with an `8m 20s` timer. | **gauge** (timer) |
| 3 | 9-14s | Timeline stretching back `13+ billion years` toward the earliest galaxies. | **timeline_scale** |
| 4 | 14-23s | Blue wave traveling across expanding spacetime grid. | **waves** (travel) |
| 5 | 23-29s | Wave visibly stretching into longer, glowing red/infrared wavelengths (cosmological redshift). | **redshift_stretch** |
| 6 | 29-34s | JWST deep-field image revealing thousands of ancient, redshifted galaxies. | **space** (orbits) |
| 7 | 34-38s | Quiz prompt card to wrap up the Cars & Space pack. | **end_card** |

### clip-cars-11: Why Race Cars Have Flat Floors

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Race car silhouette with glowing airflow underneath and a downforce gauge needle sweeping up. | **gauge** (dial) |
| 2 | 4-9s | Bumpy street underbody vs. smooth flat race floor side-by-side with drag bars. | **venturi_airflow** |
| 3 | 9-14s | Exploded cross-section: chassis + Venturi floor tunnel + asphalt road. | **layers** |
| 4 | 14-23s | High-speed air streamlines squeezing through the narrow underbody throat and accelerating. | **flow_chain** |
| 5 | 23-29s | Pressure curve dropping sharply inside the tunnel while downforce arrows press the car down. | **line_graph** |
| 6 | 29-34s | Wing downforce vs. floor ground-effect downforce side-by-side with `2x` efficiency bars. | **compare** |
| 7 | 34-38s | Next-episode card pointing to Episode 22 (`clip-cars-12`). | **end_card** |

### clip-cars-12: How Anti-Lag Keeps Turbo Cars Explosive

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Rally exhaust pipe firing bright orange flames with a boost gauge pinned at `100%`. | **turbo_spool** |
| 2 | 4-9s | Normal turbo boost curve dipping vs. flat anti-lag boost curve on a graph. | **line_graph** |
| 3 | 9-14s | Meshing turbine and compressor gears slowing down when throttle closes. | **gears** |
| 4 | 14-23s | Flow chain: cylinder -> exhaust manifold -> turbo turbine -> intake air. | **piston_cycle** |
| 5 | 23-29s | Spark flash and explosion inside the exhaust manifold spinning the turbine wheel fast. | **impact** (burst) |
| 6 | 29-34s | Top-down car swerving through a tight chicane with boost needle snapping upright. | **vehicle_run** |
| 7 | 34-38s | Next-episode card pointing to Episode 23 (`clip-cars-13`). | **end_card** |

### clip-cars-13: Why Carbon-Ceramic Brakes Glow Orange Without Melting

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Glowing brake rotor behind a wheel with a thermometer climbing to `1,000°C`. | **brake_thermal** |
| 2 | 4-9s | Iron rotor vs. carbon-ceramic rotor side-by-side under rising heat bars. | **compare** |
| 3 | 9-14s | Exploded cross-section: carbon fiber weave + silicon carbide matrix + brake caliper. | **layers** |
| 4 | 14-23s | Rising heat particles pouring off an iron brake disc as its stopping curve fades. | **line_graph** |
| 5 | 23-29s | Thermal shock test: iron disc cracking vs. carbon-ceramic disc staying intact. | **impact** (hit) |
| 6 | 29-34s | Weight scale comparing `50%` lighter carbon rotor next to heavy iron rotor. | **bars** |
| 7 | 34-38s | Next-episode card pointing to Episode 24 (`clip-cars-14`). | **end_card** |

### clip-cars-14: How Active Suspension Predicts Potholes

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Car wheel stepping cleanly over a speed bump while a coffee cup stays flat. | **active_suspension** |
| 2 | 4-9s | Passive spring impact shockwave vs. smooth active suspension side-by-side. | **compare** |
| 3 | 9-14s | Flow chain: camera -> road-scan computer -> wheel actuator -> flat cabin. | **flow_chain** |
| 4 | 14-23s | Scanning grid sweeping over asphalt bumps ahead of the front tire. | **grid** |
| 5 | 23-29s | Fast timer counting milliseconds as piston bars raise and lower each wheel. | **piston_cycle** |
| 6 | 29-34s | Graph comparing bumpy wheel curve vs. flat cabin line. | **line_graph** |
| 7 | 34-38s | Next-episode card pointing to Episode 25 (`clip-cars-15`). | **end_card** |

### clip-cars-15: Why Two-Stroke Engines Pack Double the Punch

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Lightweight two-stroke piston firing rapidly with a tachometer needle snapping high. | **piston_cycle** |
| 2 | 4-9s | Two-stroke vs. four-stroke engine side-by-side showing `1x` vs. `2x` power strokes per turn. | **compare** |
| 3 | 9-14s | Exploded cross-section: cylinder + side ports + moving piston + crank shaft. | **layers** |
| 4 | 14-23s | Gas molecules bouncing inside the cylinder as exhaust exits and fresh fuel enters. | **particle_field** (molecules) |
| 5 | 23-29s | Power-to-weight bars climbing higher for the two-stroke against a four-stroke block. | **bars** |
| 6 | 29-34s | Flow chain: mixed oil and fuel -> combustion flash -> exhaust smoke particles. | **flow_chain** |
| 7 | 34-38s | Next-episode card pointing to Episode 26 (`clip-space-11`). | **end_card** |

### clip-space-11: How Gravity Assists Steal Speed From Planets

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Tiny spacecraft whipping around a ringed planet in deep space. | **gravity_slingshot** |
| 2 | 4-9s | Speedometer gauge jumping upward as a ball bounces off a moving train icon. | **gauge** (dial) |
| 3 | 9-14s | Still planet vs. orbiting planet side-by-side showing zero gain vs. huge boost. | **compare** |
| 4 | 14-23s | Spacecraft curving cleanly through a planet's orbit around the Sun. | **space** (orbits) |
| 5 | 23-29s | Velocity curve spiking sharply upward right after the slingshot pass. | **line_graph** |
| 6 | 29-34s | Flow chain: Earth -> Venus -> Jupiter -> outer solar system trajectory. | **flow_chain** |
| 7 | 34-38s | Next-episode card pointing to Episode 27 (`clip-space-12`). | **end_card** |

### clip-space-12: Why Rockets Fly Sideways Right After Launch

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Rocket arcing gracefully sideways above Earth's curved horizon. | **rocket_gravity_turn** |
| 2 | 4-9s | Straight-up path vs. curved orbital arc side-by-side with altitude bars. | **compare** |
| 3 | 9-14s | Gravity gauge showing `90%` pull still active at orbital height. | **gauge** (dial) |
| 4 | 14-23s | Orbiting spacecraft circling Earth while gravity arrows pull inward. | **space** (orbits) |
| 5 | 23-29s | Speedometer needle sweeping up to `28,000 km/h` as trajectory flattens into orbit. | **gauge** (dial) |
| 6 | 29-34s | Flow chain: vertical launch -> thick atmosphere -> gravity turn -> orbital speed. | **flow_chain** |
| 7 | 34-38s | Next-episode card pointing to Episode 28 (`clip-space-13`). | **end_card** |

### clip-space-13: How Neutron Stars Spin 700 Times a Second

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Glowing neutron star whipping twin lighthouse beams through a dark starfield. | **pulsar_spin** |
| 2 | 4-9s | Large slow star vs. tiny fast neutron star side-by-side with spin bars. | **compare** |
| 3 | 9-14s | Giant star morphing into a dense city-sized sphere in a flash. | **morph** |
| 4 | 14-23s | Shockwave explosion outward while the inner core collapses inward. | **impact** (burst) |
| 5 | 23-29s | Counter ticking rapidly up to `700` rotations per second as radius shrinks. | **gauge** (timer) |
| 6 | 29-34s | Radio waves pulsing steadily toward Earth as the lighthouse beam sweeps past. | **waves** (travel) |
| 7 | 34-38s | Next-episode card pointing to Episode 29 (`clip-space-14`). | **end_card** |

### clip-space-14: Why Lagrange Points Are Space's Parking Spots

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Space telescope hovering steadily in deep space behind Earth's night side. | **space** (orbits) |
| 2 | 4-9s | Normal outer orbit drifting behind vs. locked Lagrange orbit side-by-side. | **lagrange_points** |
| 3 | 9-14s | Solar system map showing five glowing pins from L1 to L5 around Earth. | **map_pin** (drop) |
| 4 | 14-23s | Spacetime gravity well curving around Sun and Earth with balanced force nodes. | **network** |
| 5 | 23-29s | Sun + Earth gravity bars balancing orbital speed at `1.5 million km`. | **layers** |
| 6 | 29-34s | Flow chain: Sun heat -> sunshield -> cold mirror -> deep space view. | **flow_chain** |
| 7 | 34-38s | Next-episode card pointing to Episode 30 (`clip-space-15`). | **end_card** |

### clip-space-15: How Ion Thrusters Beat Chemical Rockets Over Time

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Deep-space probe glowing with a bright blue ion exhaust beam. | **ion_thruster** |
| 2 | 4-9s | Chemical rocket flame vs. blue ion thruster side-by-side with fuel efficiency bars. | **compare** |
| 3 | 9-14s | Flow chain: solar panel -> xenon tank -> electric grid -> blue ion beam. | **flow_chain** |
| 4 | 14-23s | Charged xenon molecules accelerating rapidly out of an electric thruster nozzle. | **particle_field** (molecules) |
| 5 | 23-29s | Velocity graph: chemical spike flattening early vs. ion curve climbing steadily past it. | **line_graph** |
| 6 | 29-34s | Spacecraft orbiting Vesta and Ceres in an asteroid belt diorama. | **space** (orbits) |
| 7 | 34-38s | Clean end card wrapping up the Cars & Space 10-episode collection. | **end_card** |

### clip-space-16: Why Time Slows Down Near a Black Hole

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Black hole accretion disk and glowing photon ring around the event horizon. | **black_hole_lens** |
| 2 | 4-9s | Phrase-by-phrase beat animation of clocks ticking in sync across space. | **dynamic_scene** |
| 3 | 9-14s | Phrase-by-phrase beat animation of a watch orbiting closer and slowing down. | **space** (orbits) |
| 4 | 14-23s | Phrase-by-phrase beat animation of mass bending space and stretching time. | **dynamic_scene** |
| 5 | 23-29s | Light wave visibly stretching into longer, slower redshift wavelengths. | **redshift_stretch** |
| 6 | 29-34s | Phrase-by-phrase beat animation of Earth gravity, satellites, and adjusting clocks. | **dynamic_scene** |
| 7 | 34-38s | Clean end card wrapping up the black hole episode. | **end_card** |

### clip-space-17: Why Black Holes Actually Glow Brighter Than Galaxies

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Black hole accretion disk and glowing photon ring blazing in deep space. | **black_hole_lens** |
| 2 | 4-9s | Pitch-black void vs. bright quasar beaming `1,000x` galaxy light side-by-side. | **compare** |
| 3 | 9-14s | Phrase-by-phrase beat animation of distant quasars shining across billions of stars. | **dynamic_scene** |
| 4 | 14-23s | Gas molecules swirling and colliding in a crowded cosmic traffic jam. | **space** (orbits) |
| 5 | 23-29s | Thermometer gauge climbing rapidly as friction heats the spinning disk. | **gauge** (thermo) |
| 6 | 29-34s | Flow chain: spinning disk -> twin plasma jets -> telescope mirror -> Earth. | **telescope_mirror** |
| 7 | 34-38s | Clean end card wrapping up the quasar black hole episode. | **end_card** |

## core_themes_batch2_scripts.md (12 episodes)

### clip-code-2: What an API Actually Is in 30 Seconds

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Map pin dropping onto a city street with live data pulse. | **map_pin** (drop) |
| 2 | 4-9s | Phrase-by-phrase beat animation of weather, payment, and map apps syncing. | **dynamic_scene** |
| 3 | 9-14s | Padlock vault protecting server code from outside apps. | **lock_key** (send) |
| 4 | 14-23s | Flow chain: mobile app -> API waiter -> kitchen server -> response. | **flow_chain** |
| 5 | 23-29s | Data packets routing cleanly with a `200` status badge. | **data_packet_route** |
| 6 | 29-34s | Network nodes connecting securely around a central API hub. | **network** |
| 7 | 34-38s | Clean end card looping back to the opening hook. | **end_card** |

### clip-fin-2: Why Starting 5 Years Earlier Beats Doubling Your Monthly SIP

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Early small investor vs. late double investor side-by-side with wealth bars. | **compare** |
| 2 | 4-9s | Clock counter ticking forward `5 years` beside a savings jar. | **gauge** (timer) |
| 3 | 9-14s | Phrase-by-phrase beat animation of money snowballs rolling and growing. | **dynamic_scene** |
| 4 | 14-23s | Exponential growth curve climbing steeply past a flat linear line. | **line_graph** |
| 5 | 23-29s | Bar chart showing final wealth ratio jumping higher for the early start. | **bars** |
| 6 | 29-34s | Flow chain: small deposit -> returns -> more returns -> wealth. | **flow_chain** |
| 7 | 34-38s | Clean end card looping back to the opening hook. | **end_card** |

### clip-comm-2: BLUF: Put the Bottom Line Up Front in Every Email

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Phrase-by-phrase beat animation of an inbox alert and reading eyes. | **dynamic_scene** |
| 2 | 4-9s | Buried ask email vs. crisp BLUF email side-by-side. | **compare** |
| 3 | 9-14s | Exploded layers: Bottom Line + Key Context + Supporting Data. | **layers** |
| 4 | 14-23s | Flow chain: decision first -> context -> quick reply. | **flow_chain** |
| 5 | 23-29s | Grid of email lines highlighting the top row in bright green. | **grid** |
| 6 | 29-34s | Timer gauge showing reading time cut by `50%`. | **gauge** (timer) |
| 7 | 34-38s | Clean end card looping back to the opening hook. | **end_card** |

### clip-ai-2: Few-Shot Examples Beat Long Instructions

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Phrase-by-phrase beat animation of AI nodes locking onto a pattern. | **dynamic_scene** |
| 2 | 4-9s | Long rule wall vs. 2-example prompt side-by-side with accuracy bars. | **compare** |
| 3 | 9-14s | Network mesh lighting up matching pattern nodes. | **network** |
| 4 | 14-23s | Flow chain: example 1 -> example 2 -> exact AI output. | **flow_chain** |
| 5 | 23-29s | Error curve dropping sharply on a line graph. | **line_graph** |
| 6 | 29-34s | Grid of output cards snapping into uniform alignment. | **morph** |
| 7 | 34-38s | Clean end card looping back to the opening hook. | **end_card** |

### clip-psych-2: The Sunk Cost Fallacy in 30 Seconds

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Phrase-by-phrase beat animation of a movie ticket and ticking clock. | **dynamic_scene** |
| 2 | 4-9s | Past sunk cost vs. future value side-by-side with bar gauges. | **compare** |
| 3 | 9-14s | Pendulum swinging between past loss and future gain. | **pendulum_oscillate** |
| 4 | 14-23s | Loss curve climbing downward on a graph as time keeps passing. | **line_graph** |
| 5 | 23-29s | Padlock cutting off past expenses to protect future time. | **lock_key** (send) |
| 6 | 29-34s | Flow chain: fresh question -> honest no -> better path. | **flow_chain** |
| 7 | 34-38s | Clean end card looping back to the opening hook. | **end_card** |

### clip-career-2: Rewrite Resume Bullets as Impact + How

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Stopwatch timer counting down `6` seconds rapidly. | **gauge** (timer) |
| 2 | 4-9s | Vague duty line vs. quantified `30%` impact bullet side-by-side. | **compare** |
| 3 | 9-14s | Phrase-by-phrase beat animation of a resume card transforming. | **dynamic_scene** |
| 4 | 14-23s | Flow chain: measurable impact -> action verb -> tool used. | **flow_chain** |
| 5 | 23-29s | Bar chart jumping `30%` higher on recruiter callback rate. | **line_graph** |
| 6 | 29-34s | Grid of three resume bullets lighting up green one by one. | **grid** |
| 7 | 34-38s | Clean end card looping back to the opening hook. | **end_card** |

### clip-prod-2: Time-Blocking Beats Endless To-Do Lists

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Phrase-by-phrase beat animation of overflowing tasks and a ticking clock. | **dynamic_scene** |
| 2 | 4-9s | Endless checklist vs. clean time-blocked grid side-by-side. | **compare** |
| 3 | 9-14s | Calendar grid blocks locking into place in bright green. | **grid** |
| 4 | 14-23s | Gauge needle showing `8 hours` capacity vs. overloaded tasks. | **gauge** (timer) |
| 5 | 23-29s | Flow chain: top priority -> 2-hour block -> deep focus. | **flow_chain** |
| 6 | 29-34s | Padlock shield guarding morning focus hours from pings. | **lock_key** (send) |
| 7 | 34-38s | Clean end card looping back to the opening hook. | **end_card** |

### clip-design-2: The 60-30-10 Rule for Clean UI and Slides

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Prism splitting white light into a clean balanced color spectrum. | **prism_spectrum** |
| 2 | 4-9s | Chaotic rainbow screen vs. calm `60-30-10` layout side-by-side. | **compare** |
| 3 | 9-14s | Bar chart showing `60%`, `30%`, and `10%` color proportions. | **line_graph** |
| 4 | 14-23s | Exploded layers: 60% base canvas + 30% card surface + 10% accent button. | **layers** |
| 5 | 23-29s | Phrase-by-phrase beat animation of an accent button pulling focus. | **dynamic_scene** |
| 6 | 29-34s | Grid of clean UI cards snapping into `60-30-10` harmony. | **morph** |
| 7 | 34-38s | Clean end card looping back to the opening hook. | **end_card** |

### clip-biz-2: LTV vs CAC: The Survival Ratio of Any Business

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Phrase-by-phrase beat animation of rising users vs. falling cash. | **dynamic_scene** |
| 2 | 4-9s | CAC ad spend vs. LTV lifetime profit side-by-side with `3x` bars. | **compare** |
| 3 | 9-14s | Gauge needle climbing toward a `3x` survival target. | **gauge** (dial) |
| 4 | 14-23s | Flow chain: ad spend -> new customer -> repeat profit -> scale. | **flow_chain** |
| 5 | 23-29s | Line graph showing profitable `3x` curve pulling above break-even. | **line_graph** |
| 6 | 29-34s | Bar chart comparing `1x` burn vs. `3x` sustainable growth. | **bars** |
| 7 | 34-38s | Clean end card looping back to the opening hook. | **end_card** |

### clip-health-2: Caffeine’s 5-Hour Half-Life & the 2 PM Cutoff

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Clock timer ticking from `4 PM` to `9 PM` beside a coffee cup. | **gauge** (timer) |
| 2 | 4-9s | Deep sleep brain waves vs. fragmented sleep waves side-by-side. | **compare** |
| 3 | 9-14s | Decay curve dropping `50%` every `5 hours` on a line graph. | **line_graph** |
| 4 | 14-23s | Battery cell recharging slowly when caffeine blocks sleep. | **battery_charge** |
| 5 | 23-29s | Phrase-by-phrase beat animation of liver clearing caffeine molecules. | **dynamic_scene** |
| 6 | 29-34s | Flow chain: 2 PM cutoff -> cleared caffeine -> deep sleep. | **flow_chain** |
| 7 | 34-38s | Clean end card looping back to the opening hook. | **end_card** |

### clip-data-2: XLOOKUP Replaces VLOOKUP’s Biggest Headaches

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Spreadsheet grid cells flashing red on a broken column shift. | **grid** |
| 2 | 4-9s | Fragile VLOOKUP vs. flexible XLOOKUP side-by-side. | **compare** |
| 3 | 9-14s | Phrase-by-phrase beat animation of counting columns vs. direct lookup. | **dynamic_scene** |
| 4 | 14-23s | Data packet routing cleanly from lookup column to return column. | **data_packet_route** |
| 5 | 23-29s | Padlock locking exact-match accuracy even when columns move. | **lock_key** (send) |
| 6 | 29-34s | Flow chain: lookup value -> search array -> return array -> clean result. | **flow_chain** |
| 7 | 34-38s | Clean end card looping back to the opening hook. | **end_card** |

### clip-writing-2: Cut Zombie Nouns to Make Prose Punchy

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Phrase-by-phrase beat animation of heavy words shrinking into crisp verbs. | **dynamic_scene** |
| 2 | 4-9s | Wordy zombie noun vs. punchy strong verb side-by-side with `50%` shorter bars. | **compare** |
| 3 | 9-14s | Bloated phrase morphing into a single sharp action verb. | **morph** |
| 4 | 14-23s | Flow chain: weak helper -> frozen noun -> revived verb -> clear sentence. | **flow_chain** |
| 5 | 23-29s | Bar chart showing reading speed jumping higher with active verbs. | **line_graph** |
| 6 | 29-34s | Grid of '-tion' endings lighting up and snapping into clean verbs. | **grid** |
| 7 | 34-38s | Clean end card looping back to the opening hook. | **end_card** |

## history_art_scripts.md (21 episodes)

### clip-hist-1: Cleopatra Lived Closer to the iPhone Than the Great Pyramid

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Split-screen motion graphic: Great Pyramid on left, glowing iPhone silhouette on right, Cleopatra portrait sliding closer to the iPhone. | **artwork** |
| 2 | 4-9s | Timeline bar compressing "Ancient Egypt" into a single label, then snapping wide open. | **timeline_scale** |
| 3 | 9-14s | Timeline: Great Pyramid built `2560 BCE`, Cleopatra visiting around `50 BCE`, the pyramid already ancient. | **dynamic_scene** |
| 4 | 14-23s | Animated date markers: `2560 BCE` (Great Pyramid) and `30 BCE` (Cleopatra VII). | **timeline_scale** |
| 5 | 23-29s | Glowing distance arcs: `~2,530 yrs` vs `~2,037 yrs (to 2007)`. | **compare** |
| 6 | 29-34s | Quick montage of Old Kingdom vs Ptolemaic Alexandria coins and architecture. | **icon_burst** |
| 7 | 34-38s | Full-screen horizontal timeline zooming out across 4,500 years. | **timeline_scale** |

### clip-hist-2: Oxford University Is Older Than the Aztec Empire

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Bold comparison card: Oxford spires vs Aztec stepped temple. | **compare** |
| 2 | 4-9s | Two mental-map folders labeled "Medieval" and "Ancient" swapping places. | **dynamic_scene** |
| 3 | 9-14s | World map zooming from England to central Mexico. | **map_pin** (drop) |
| 4 | 14-23s | Parallel timeline bars: `1096 CE Oxford` lighting up first, then `1325 CE Tenochtitlan`. | **timeline_scale** |
| 5 | 23-29s | `1428 CE Aztec Empire` marker appearing while Oxford’s bar already spans 332 years. | **bars** |
| 6 | 29-34s | Overlapping global timeline ribbons showing simultaneous civilizations. | **timeline_scale** |
| 7 | 34-38s | Clean end-card with side-by-side timeline bars. | **end_card** |

### clip-hist-3: Why Roman Concrete Outlasts Modern Concrete

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Cracked modern highway vs intact Roman harbor pier and Pantheon dome. | **compare** |
| 2 | 4-9s | Close-up of a crumbling concrete curb beside a street. | **dynamic_scene** |
| 3 | 9-14s | Macro zoom: Roman mortar with tiny white lime specks vs. smooth modern concrete. | **compare** |
| 4 | 14-23s | Animated recipe diagram: `Volcanic Ash (Pozzolana) + Hot Quicklime + Water`. | **layers** |
| 5 | 23-29s | Cross-section animation: hairline crack fills with water, lime clast dissolves, crystals bridge the gap. | **impact** (hit) |
| 6 | 29-34s | Modern lab core sample and low-carbon construction graphic. | **dynamic_scene** |
| 7 | 34-38s | Sunlight sweeping through the Pantheon oculus onto a clean end card. | **end_card** |

### clip-hist-4: The Shortest War in History Lasted 38 Minutes

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Stopwatch ticking rapidly from `00:00` to `38:00`. | **gauge** (dial) |
| 2 | 4-9s | Quick visual comparison: a 38-minute timer next to a TV progress bar. | **bars** |
| 3 | 9-14s | Map zooming into East Africa and the island of Zanzibar (`August 27, 1896`). | **map_pin** (drop) |
| 4 | 14-23s | Historical archival-style illustration of Zanzibar’s palace and harbor. | **dynamic_scene** |
| 5 | 23-29s | Clock face sweeping from `9:02 AM` to `9:40 AM` with naval silhouettes offshore. | **crowd** |
| 6 | 29-34s | Side-by-side bars: British naval firepower vs. the palace defenses, the gap glaring. | **compare** |
| 7 | 34-38s | Clean historical summary card: `Anglo-Zanzibar War • 38 Minutes`. | **end_card** |

### clip-hist-5: How the Printing Press Triggered an Information Explosion

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Illuminated medieval manuscript next to a price-comparison icon of a cottage. | **dynamic_scene** |
| 2 | 4-9s | Modern smartphone scrolling text morphing into lead type blocks. | **morph** |
| 3 | 9-14s | Side-by-side: fixed carved woodblock vs individual movable metal letters. | **compare** |
| 4 | 14-23s | Animated press mechanism: lead alloy letters locking into a frame, ink roller, screw press descending. | **gears** |
| 5 | 23-29s | Exponential curve rising across a map of Europe (`1450 -> 1500`). | **line_graph** |
| 6 | 29-34s | Icons of science diagrams, pamphlets, and public reading rooms lighting up. | **icon_burst** |
| 7 | 34-38s | Printed broadsheet morphing into a modern feed card. | **end_card** |

### clip-hist-6: Why Vikings Never Wore Horned Helmets

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Cartoon horned helmet morphing into a smooth iron Viking helmet as a red myth stamp slams down. | **morph** |
| 2 | 4-9s | Quick flashes of sports logos and comic-book Vikings. | **icon_burst** |
| 3 | 9-14s | Question mark bobbing over a Norse longship rocking on ocean waves. | **waves** (travel) |
| 4 | 14-23s | Exploded cross-section of the Gjermundbu helmet: iron dome + spectacle guard + leather liner. | **layers** |
| 5 | 23-29s | Vintage 1876 Bayreuth opera stage sketch showing Carl Emil Doepler’s horned costume. | **artwork** |
| 6 | 29-34s | Split comparison: `Archaeology (Iron Dome)` vs `1876 Opera Costume`. | **compare** |
| 7 | 34-38s | Horned opera helmet vs. smooth iron battle helmet, the real one glowing. | **dynamic_scene** |

### clip-hist-7: The Silk Road Carried Ideas, Not Just Silk

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Animated network of glowing overland and maritime routes from Chang’an to the Mediterranean. | **flow_chain** |
| 2 | 4-9s | Network nodes pulsing like data packets across oasis cities (Samarkand, Dunhuang). | **network** |
| 3 | 9-14s | Camel caravan silhouette crossing desert dunes alongside an Indian Ocean dhow. | **dynamic_scene** |
| 4 | 14-23s | Icons of spices, Roman glass, and horses alongside scrolling manuscripts. | **icon_burst** |
| 5 | 23-29s | Four glowing badges moving westward/eastward: `Buddhism`, `Paper`, `Compass`, `Gunpowder`. | **dynamic_scene** |
| 6 | 29-34s | Modern compass/GPS and open book linking back to the ancient map. | **map_pin** (drop) |
| 7 | 34-38s | Silk Road nodes in Chang'an, Samarkand, Baghdad and Venice wiring up as trade lines light across Eurasia. | **network** |

### clip-hist-8: Why Napoleon Wasn’t Actually Short

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Silhouette of Napoleon next to an average-height 1800s French soldier line. | **dynamic_scene** |
| 2 | 4-9s | Dictionary pop-up `Napoleon Complex` morphing into a tiny caricature of Napoleon. | **artwork** |
| 3 | 9-14s | Vintage engraving of Napoleon standing beside his towering Imperial Guard. | **dynamic_scene** |
| 4 | 14-23s | Animated ruler comparing `5'2" (French pied/pouce)` vs `~5'6"–5'7" (1.69 m)`. | **scale_ruler** |
| 5 | 23-29s | James Gillray-style British caricature exaggerating him as tiny. | **artwork** |
| 6 | 29-34s | Two-part formula graphic: `Unit Confusion + Propaganda = 200-Year Myth`. | **equation** |
| 7 | 34-38s | Clean ruler icon snapping into metric `1.69 m`. | **morph** |

### clip-hist-9: How the Antikythera Mechanism Was an Ancient Analog Computer

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Corroded green bronze fragment dissolving into a gleaming 3D gear reconstruction. | **morph** |
| 2 | 4-9s | Modern watch gears fading into underwater Mediterranean ruins. | **gears** |
| 3 | 9-14s | Map pin on Antikythera island (`1901 discovery`). | **map_pin** (drop) |
| 4 | 14-23s | X-ray tomography slice revealing 30+ interlocking triangular-toothed gears. | **gears** |
| 5 | 23-29s | Virtual hand crank turning dials: Moon phase orb rotating, eclipse dial aligning, Olympic 4-year dial ticking. | **eclipse_transit** |
| 6 | 29-34s | Side-by-side of ancient Greek inscriptions and modern mechanical calculators. | **dynamic_scene** |
| 7 | 34-38s | Slow rotation of the reconstructed bronze cosmos dial. | **gauge** (dial) |

### clip-hist-10: Why the Library of Alexandria Wasn’t Lost in One Fire

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Dramatic burning scroll animation rewinding into a multi-century timeline. | **timeline_scale** |
| 2 | 4-9s | Movie-poster-style flame graphic fading to calm archival parchment. | **dynamic_scene** |
| 3 | 9-14s | Rows of papyrus cubbies emptying one by one while a scroll counter ticks down. | **gauge** (timer) |
| 4 | 14-23s | Map of Alexandria’s harbor (`48 BCE`) showing fire near docks while the Mouseion/Library continues. | **map_pin** (drop) |
| 5 | 23-29s | Timeline ticks: `Patronage Decline`, `272 CE Aurelian`, `391 CE Serapeum`, scrolls gradually dimming. | **timeline_scale** |
| 6 | 29-34s | Fragile papyrus flaking vs scribes copying manuscripts onto durable parchment. | **compare** |
| 7 | 34-38s | A single preserved scroll glowing as a clean end card fades in. | **end_card** |

### clip-art-1: Why the Mona Lisa Became Famous: The 1911 Theft

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | *Mona Lisa* frame lifted off a museum wall, leaving four empty hooks. | **empty_wall** |
| 2 | 4-9s | Crowd of smartphone cameras flashing in front of the Louvre’s protective glass. | **crowd** |
| 3 | 9-14s | Panning past other Renaissance paintings in the Salon Carré. | **artwork** |
| 4 | 14-23s | Silhouette of Vincenzo Peruggia: the frame lifted off the wall, leaving four empty hooks. | **empty_wall** |
| 5 | 23-29s | Spinning 1911 newspaper front pages (`"LA JOCONDE VOLÉE!"`) and visitors queuing at the empty wall. | **dynamic_scene** |
| 6 | 29-34s | Newspapers flying in as the painting travels Florence -> Paris, crowds following it home. | **flow_chain** |
| 7 | 34-38s | *Mona Lisa* painting under a sweeping museum spotlight as camera flashes pop. | **artwork** |

### clip-art-2: Van Gogh’s Starry Night and the Physics of Turbulent Flow

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | High-res swirl of *The Starry Night* overlaid with glowing streamline vectors. | **flow_chain** |
| 2 | 4-9s | Cream swirling into dark coffee: turbulent particles spinning into smaller and smaller eddies. | **particle_field** (air) |
| 3 | 9-14s | Date stamp `1889` morphing into `1941 (Kolmogorov)`. | **timeline_scale** |
| 4 | 14-23s | Pixel/luminance heatmap scanning across the blue-and-yellow sky vortices. | **grid** |
| 5 | 23-29s | Clean log-log energy-cascade curve aligning with the painted swirls. | **line_graph** |
| 6 | 29-34s | Split screen: satellite cloud vortex beside Van Gogh’s brushstrokes. | **space** (orbits) |
| 7 | 34-38s | Full canvas glowing softly as vectors fade. | **artwork** |

### clip-art-3: Why Ancient Greek Statues Were Brightly Painted

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | White marble bust suddenly snapping into vivid red, blue, and gold polychromy. | **morph** |
| 2 | 4-9s | Slow pan through a serene white-marble museum gallery. | **artwork** |
| 3 | 9-14s | Time-lapse of rain and soil washing color off a carved surface. | **particle_field** (rain) |
| 4 | 14-23s | Renaissance sculptor admiring weathered white marble and copying it unpainted. | **artwork** |
| 5 | 23-29s | UV/raking-light beam sweeping across a statue, lighting up pigment hotspots (`Egyptian Blue`, `Cinnabar`). | **flow_chain** |
| 6 | 29-34s | Side-by-side: bare marble vs scientific color reconstruction. | **compare** |
| 7 | 34-38s | Full-color ancient temple frieze gleaming in sunlight. | **artwork** |

### clip-art-4: How Vermeer May Have Used Camera Obscura Optics

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Close-up of Vermeer’s *The Milkmaid* or *Girl with a Pearl Earring* bathed in window light. | **artwork** |
| 2 | 4-9s | A grid of city lights blurring into soft bokeh circles as the lens defocuses. | **grid** |
| 3 | 9-14s | Macro zoom onto tiny pearl-like specular dots on bread and brass in Vermeer’s brushwork. | **artwork** |
| 4 | 14-23s | Cutaway diagram of a 17th-century camera obscura box: light passing through a glass lens onto a ground-glass screen. | **layers** |
| 5 | 23-29s | Camera obscura: window light -> lens -> image projected on the wall, highlights blooming. | **flow_chain** |
| 6 | 29-34s | Paint mixing on an artist's palette as brushstrokes lay window light onto the canvas. | **artwork** |
| 7 | 34-38s | Sunlit Delft interior with light sweeping across it, fading into the end card. | **end_card** |

### clip-art-5: Why Renaissance Painters Invented Linear Perspective

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Flat medieval gold-ground painting morphing into a deep Renaissance piazza. | **artwork** |
| 2 | 4-9s | Railway tracks converging on a glowing vanishing point as a train travels into the distance. | **flow_chain** |
| 3 | 9-14s | Brunelleschi's mirror test: painted panel vs. the real Florence Baptistery, matching line for line. | **compare** |
| 4 | 14-23s | Glowing orthogonal grid lines snapping out from a central vanishing point. | **grid** |
| 5 | 23-29s | Checkered floor tiles and classical arches snapping cleanly into 3D proportion. | **dynamic_scene** |
| 6 | 29-34s | Quick cuts: architectural CAD wireframe, comic-book street, 3D game corridor. | **icon_burst** |
| 7 | 34-38s | Perspective lines converging on one glowing vanishing point, then the end card. | **end_card** |

### clip-art-6: The Hidden Skull in Holbein’s The Ambassadors

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Full view of Holbein’s *The Ambassadors* (1533), spotlighting the strange grey slash at bottom center. | **artwork** |
| 2 | 4-9s | Sidewalk chalk drawing morphing from a flat smear into a deep 3D hole as the camera walks around it. | **morph** |
| 3 | 9-14s | Pan across *The Ambassadors* painting: silk robes, celestial globe and lute, then down to the strange smear. | **artwork** |
| 4 | 14-23s | Camera panning around the flat canvas toward an acute right-hand angle. | **dynamic_scene** |
| 5 | 23-29s | The stretched smear morphing into a crisp three-dimensional skull (`Memento Mori`) as the viewing angle sharpens. | **morph** |
| 6 | 29-34s | Anamorphic projection: skull -> stretched smear -> viewer's eye at a sharp angle. | **flow_chain** |
| 7 | 34-38s | Canvas returning to front view with subtle highlight on the hidden skull. | **artwork** |

### clip-art-7: How Ultramarine Blue Was Worth More Than Gold

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Balance scale: gold coins vs. a bowl of ultramarine powder, the blue side outweighing the gold. | **compare** |
| 2 | 4-9s | Modern craft-store paint tubes fading into a 15th-century apothecary chest. | **dynamic_scene** |
| 3 | 9-14s | A blue stone travels Afghan lapis mines -> Venice -> Florentine workshop. | **flow_chain** |
| 4 | 14-23s | Animated trade route from Badakhshan, Afghanistan across the Mediterranean to Venice. | **dynamic_scene** |
| 5 | 23-29s | Lapis stone morphing into fine ultramarine powder, then into a glowing blue robe. | **morph** |
| 6 | 29-34s | Pigment price bars: ultramarine towering over vermilion and earth tones. | **bars** |
| 7 | 34-38s | A single ultramarine brushstroke sweeping across the end card. | **end_card** |

### clip-art-8: Why Picasso Mastered Realism Before Abstracting

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Rapid morph from academic charcoal study to bold geometric Cubist portrait. | **cubist_fracture** |
| 2 | 4-9s | Speech-bubble graphic: `"My kid could paint that"` fading out. | **dynamic_scene** |
| 3 | 9-14s | Timeline rewinding to Barcelona, `1897 (Age 15)`. | **timeline_scale** |
| 4 | 14-23s | Pan across the *Science and Charity* (1897) painting: lifelike doctor, nun and patient in a spotlight. | **artwork** |
| 5 | 23-29s | Visual progression: Academic realism -> Blue Period -> Analytical Cubism -> simplified line-art bull. | **flow_chain** |
| 6 | 29-34s | Clean icons of paintbrush, code brackets, and pen aligning on "Fundamentals". | **icon_burst** |
| 7 | 34-38s | A realistic portrait morphing into a bold minimalist line drawing in one fluid stroke. | **morph** |

### clip-art-9: How Japanese Woodblock Prints Reshaped Impressionism

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Hokusai’s *Great Wave* woodblock print blending seamlessly into Monet’s water lilies. | **artwork** |
| 2 | 4-9s | Viewfinder grid cropping a figure off the edge of the frame, crop lines sliding into place. | **grid** |
| 3 | 9-14s | 1850s trade route arrow from Edo-period Japan to Paris. | **flow_chain** |
| 4 | 14-23s | *Ukiyo-e* prints by Hokusai and Hiroshige fanning out on a Parisian studio table. | **artwork** |
| 5 | 23-29s | Side-by-side comparisons: Hiroshige’s *Sudden Shower* beside Van Gogh’s *Bridge in the Rain*; Degas’s off-center dancers. | **compare** |
| 6 | 29-34s | Venn diagram of Eastern composition + Western oil color merging. | **layers** |
| 7 | 34-38s | Bold woodblock-inspired border framing the final takeaway. | **end_card** |

### clip-art-10: Why the Rule of Thirds & Golden Ratio Guide the Eye

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Subject centered vs. subject on a rule-of-thirds intersection, the off-center frame lighting up. | **compare** |
| 2 | 4-9s | Smartphone camera UI showing the 3x3 grid snapping over a landscape. | **grid** |
| 3 | 9-14s | Eye-tracking heat-path bouncing gently across an off-center composition. | **particle_field** (heat) |
| 4 | 14-23s | Comparison: dead-center lock vs 3x3 thirds grid and golden-ratio spiral (`1.618`). | **spiral** |
| 5 | 23-29s | Famous paintings and photographs overlaid with thirds lines showing breathing room. | **artwork** |
| 6 | 29-34s | Quick UI card, presentation slide, and photo framing examples snapping into thirds. | **icon_burst** |
| 7 | 34-38s | Clean 3x3 grid fading out over a balanced frame. | **grid** |

### clip-art-11: Why Picasso Painted Guernica Only in Black and White

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-4s | Monumental monochrome canvas draining all color into stark black and white. | **guernica_monochrome** |
| 2 | 4-9s | Bright color palette vs. black-and-white ink canvas side-by-side. | **compare** |
| 3 | 9-14s | Timeline marker at `1937` with mural width `7.8 m`. | **timeline_scale** |
| 4 | 14-23s | Newspaper pages splitting into urgent front-page headlines in Paris. | **dynamic_scene** |
| 5 | 23-29s | Cubist fractured faces and sharp angular planes shifting. | **cubist_fracture** |
| 6 | 29-34s | Iconic eye-shaped sun with flashing lightbulb rays overhead. | **guernica_eye_bulb** |
| 7 | 34-38s | Clean end card wrapping up the Picasso Guernica episode. | **end_card** |

## tech_math_scripts.md (20 episodes)

### clip-tech-1: Why 99% of Internet Traffic Travels Under the Ocean

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Cut from a fluffy sky cloud icon to a dramatic cross-section plunging beneath ocean waves. | **layers** |
| 2 | 5-10s | Split-screen phone message flying across an animated world map over the Atlantic. | **map_pin** (drop) |
| 3 | 10-15s | Orbiting satellites juxtaposed with a glowing fiber cable snaking along a dark seabed trench. | **space** (orbits) |
| 4 | 15-23s | Macro 3D cutaway of a submarine cable showing hair-thin glass cores, copper sheath, and steel armor. | **layers** |
| 5 | 23-29s | Side-by-side throughput bar animation: fiber terabits dwarfing satellite bandwidth. | **bars** |
| 6 | 29-34s | Glowing submarine cable map lighting up major coastal landing stations worldwide. | **map_pin** (drop) |
| 7 | 34-38s | Camera pulls back from the ocean floor to a clean title card. | **end_card** |

### clip-tech-2: How End-to-End Encryption Hides Messages in Plain Sight

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Two glowing speech bubbles passing through a crowded silhouettes background. | **crowd** |
| 2 | 5-10s | Message packet hopping across multiple server nodes. | **network** |
| 3 | 10-15s | Question mark hovering over a server rack with a padlock icon. | **lock_key** (send) |
| 4 | 15-23s | Plaintext `"Meet at 5"` clicks into an open padlock (Public Key) and turns into hex ciphertext. | **dynamic_scene** |
| 5 | 23-29s | Ciphertext arrives at recipient phone; a glowing Private Key unlocks it back into `"Meet at 5"`. | **lock_key** (send) |
| 6 | 29-34s | Hacker silhouette intercepts packet mid-route and sees only scrambled symbols. | **data_packet_route** |
| 7 | 34-38s | Clean one-way padlock graphic fading into the closing line. | **end_card** |

### clip-tech-3: Why SSDs Have No Moving Parts

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Split comparison: slow spinning HDD vs. instant laptop wake-up. | **compare** |
| 2 | 5-10s | Hard-drive platter spinning and the actuator arm jittering, then a crash scratch as the drive drops. | **impact** (hit) |
| 3 | 10-15s | Exploded cross-section of an M.2 SSD: controller + NAND flash cells + circuit board, no moving parts. | **layers** |
| 4 | 15-23s | 3D schematic of a NAND flash cell trapping glowing blue electrons behind an oxide barrier. | **dynamic_scene** |
| 5 | 23-29s | Voltage pulse reading `0` and `1` states instantaneously across a grid. | **flow_chain** |
| 6 | 29-34s | Phone/laptop drop-test icon and instant app launch bar. | **bars** |
| 7 | 34-38s | Glowing electron grid fading to title card. | **end_card** |

### clip-tech-4: How Noise-Canceling Headphones Create Silence with Sound

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Animated sound waves colliding inside a headphone earcup and turning into a flat line. | **waves** (cancel) |
| 2 | 5-10s | Airplane window view with roaring wave graphic dimming smoothly. | **dynamic_scene** |
| 3 | 10-15s | Cutaway of headphone showing foam vs. tiny DSP microchip. | **layers** |
| 4 | 15-23s | Blue sine wave entering outer mic; DSP flips it into an inverted orange wave. | **waves** (travel) |
| 5 | 23-29s | Blue peak + orange trough align and sum to a flat zero line. | **layers** |
| 6 | 29-34s | Steady engine wave canceled cleanly vs. spiky voice wave partially passing through. | **compare** |
| 7 | 34-38s | Noise wave and anti-noise wave cancelling into a calm flat line. | **waves** (cancel) |

### clip-tech-5: Why QR Codes Still Scan When Ripped

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Paper ticket with a torn corner of a QR code still snapping open a URL on a phone. | **grid** |
| 2 | 5-10s | Montage of a coffee cup QR and a center-logo QR scanning cleanly. | **icon_burst** |
| 3 | 10-15s | Highlighted missing 25% region over a QR grid with a question mark. | **bars** |
| 4 | 15-23s | Three corner finder squares pulse cyan; parity blocks light up in teal across the matrix. | **flow_chain** |
| 5 | 23-29s | Missing squares digitally regenerate from surrounding parity data (`Level H = 30%`). | **equation** |
| 6 | 29-34s | Quick icons: Voyager/deep-space dish, Blu-ray disc, satellite. | **space** (orbits) |
| 7 | 34-38s | Crisp QR matrix morphing into "SELF-HEALING MATH". | **morph** |

### clip-tech-6: How OLED Screens Achieve True Black

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Dark room comparison: LCD glowing faint grey vs. OLED blending invisibly into darkness. | **compare** |
| 2 | 5-10s | LCD vs. OLED in a dark room: the LCD's grey backlight glow vs. OLED pixels switching fully off. | **grid** |
| 3 | 10-15s | Zoom into a pixel grid split down the middle (LCD left, OLED right). | **dynamic_scene** |
| 4 | 15-23s | LCD cross-section showing a bright white LED sheet leaking through closed liquid crystal gates. | **layers** |
| 5 | 23-29s | OLED cross-section where individual RGB organic diodes power down to 0% emission. | **bars** |
| 6 | 29-34s | Contrast meter hitting `∞:1` alongside a battery-saver indicator in dark mode. | **gauge** (dial) |
| 7 | 34-38s | Millions of tiny pixel dots clicking off one by one to pure black. | **grid** |

### clip-tech-7: Why Lithium-Ion Batteries Hate 100% and 0%

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Battery icon oscillating between red `0%` and stressed `100%`, with a health bar ticking down. | **bars** |
| 2 | 5-10s | Nightstand phone plugged in at 100% vs. frantic low-battery warning at 1%. | **compare** |
| 3 | 10-15s | Green sweet-spot zone highlighted between `20%` and `80%`. | **bars** |
| 4 | 15-23s | Animated lithium ions crowding tightly into the graphite anode at high voltage. | **battery_charge** |
| 5 | 23-29s | Electrolyte wear at 100% and copper/electrode stress at 0% shown cleanly. | **bars** |
| 6 | 29-34s | Phone Settings toggle switching on `80% Charge Limit` next to an EV dashboard. | **dynamic_scene** |
| 7 | 34-38s | Rubber band analogy stretching gently in the middle vs. snapping at extremes. | **compare** |

### clip-tech-8: How GPS Finds You with 4 Satellites

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | 3D globe with 3 glowing spheres intersecting, then a 4th satellite snapping the dot into focus. | **space** (orbits) |
| 2 | 5-10s | Phone map app zooming from street level up to 20,200 km GPS orbit. | **map_pin** (drop) |
| 3 | 10-15s | GPS satellites orbiting Earth: three distance spheres intersect, a fourth satellite fixes the clock error. | **gauge** (timer) |
| 4 | 15-23s | Satellite pulsing atomic-clock timestamp rings toward a smartphone. | **dynamic_scene** |
| 5 | 23-29s | `1 μs error = 300 m` ruler stretching across a city block. | **scale_ruler** |
| 6 | 29-34s | 4th equation term `Δt` locking in, snapping the fuzzy circle into a crisp blue dot. | **equation** |
| 7 | 34-38s | Pulsing blue GPS dot centered on a dark map. | **map_pin** (drop) |

### clip-tech-9: Why Fiber-Optic Cables Bend Light

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Straight laser beam hitting a curved glass strand and bending smoothly along its path. | **flow_chain** |
| 2 | 5-10s | Fiber cable curving around a room corner into a router. | **dynamic_scene** |
| 3 | 10-15s | Dashed arrow showing where light "should" escape, versus the beam staying inside. | **compare** |
| 4 | 15-23s | Cross-section showing high-index Core (`n₁`) and lower-index Cladding (`n₂`). | **layers** |
| 5 | 23-29s | Zoomed-in ray diagram: shallow angle hits wall and reflects 100% back inside. | **bars** |
| 6 | 29-34s | Rapid zigzag of bright laser pulses racing down a curved fiber at high speed. | **flow_chain** |
| 7 | 34-38s | A light pulse bouncing down a glass fiber hallway as the end card fades in. | **end_card** |

### clip-tech-10: How CAPTCHAs Train AI While Blocking Bots

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | 3×3 CAPTCHA grid with a cursor clicking traffic-light squares. | **grid** |
| 2 | 5-10s | Grid of CAPTCHA tiles: crosswalks, buses and bicycles lighting up as they are selected. | **dynamic_scene** |
| 3 | 10-15s | Millions of clicks -> labeled images -> neural network training data. | **flow_chain** |
| 4 | 15-23s | Split screen: Bot blocked by shield on left; labeled bounding boxes appearing on right. | **lock_key** (send) |
| 5 | 23-29s | Warped scanned book words morphing into self-driving street-scene bounding boxes. | **morph** |
| 6 | 29-34s | Cursor path comparison: organic curved human path vs. robotic straight-line bot path. | **compare** |
| 7 | 34-38s | Green checkmark turning into a stylized AI eye. | **morph** |

### clip-math-1: The Birthday Paradox: 23 People = 50% Match

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | 23 silhouette icons in a circle with `50.7% MATCH` flashing over two linked figures. | **bars** |
| 2 | 5-10s | Quick classroom scene with two students raising hands on the same calendar date. | **crowd** |
| 3 | 10-15s | `23 vs. 365` scale tilting unexpectedly. | **compare** |
| 4 | 15-23s | Lines connecting one dot to 22 others, then exploding into a full mesh connecting *every* dot to every other dot. | **network** |
| 5 | 23-29s | Counter racing up to `23 × 22 / 2 = 253 pairs`. | **equation** |
| 6 | 29-34s | Graph curve climbing steeply: `23 → 50.7%`, `70 → 99.9%`. | **line_graph** |
| 7 | 34-38s | Glowing network mesh fading to the closing line. | **end_card** |

### clip-math-2: The Monty Hall Problem: Why You Should Always Switch

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Three stylized stage doors (1, 2, 3). Door 1 highlighted; Door 3 swings open to reveal a goat. | **doors** |
| 2 | 5-10s | Big `50% / 50%?` overlay crossed out with a gentle shake. | **bars** |
| 3 | 10-15s | Three game-show doors under a spotlight, a question mark bouncing between them. | **doors** |
| 4 | 15-23s | Bracket grouping: Door 1 (`1/3`) vs. Doors 2 + 3 (`2/3`). | **layers** |
| 5 | 23-29s | Door 3 opens (goat), and the `2/3` probability bar slides entirely onto Door 2. | **doors** |
| 6 | 29-34s | 100 tiny doors appear; 98 fly open with goats, leaving your `1/100` pick vs. the `99/100` survivor. | **compare** |
| 7 | 34-38s | Door 2 opens to reveal the sports car. | **doors** |

### clip-math-3: Benford's Law: Why 1 Starts 30% of Real Numbers

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Leading-digit bars: `30.1%` start with 1, `17.6%` with 2, `12.5%` with 3, only `4.6%` with 9. | **bars** |
| 2 | 5-10s | Flat bar chart at `11.1%` across digits 1–9. | **line_graph** |
| 3 | 10-15s | Bars morphing into the steep logarithmic Benford curve (`1 = 30.1%`, `9 = 4.6%`). | **equation** |
| 4 | 15-23s | Logarithmic ruler showing wide gap between `1` and `2` vs. cramped gap between `9` and `10`. | **scale_ruler** |
| 5 | 23-29s | `+100%` jump bar (1→2) contrasted with `+11%` step (9→10). | **flow_chain** |
| 6 | 29-34s | A real column of numbers vs. a fabricated flat column, an audit scanner flagging the fake. | **compare** |
| 7 | 34-38s | Clean Benford distribution curve fading to title. | **line_graph** |

### clip-math-4: Why 0.999... Equals 1

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Bold equation `0.999... = 1` snapping into place on a dark grid. | **equation** |
| 2 | 5-10s | `0.9999 < 1` shown with a visible gap on a zoomed number line. | **scale_ruler** |
| 3 | 10-15s | An endless stream of `9`s scrolling right into infinity. | **flow_chain** |
| 4 | 15-23s | Clean two-line algebra: `1/3 = 0.333...` → `× 3` → `1 = 0.999...`. | **equation** |
| 5 | 23-29s | Number line zooming in between `0.999...` and `1`, the gap shrinking to zero. | **scale_ruler** |
| 6 | 29-34s | Number line rule: two distinct points always have a midpoint; `0.999...` and `1` merge into one dot. | **dynamic_scene** |
| 7 | 34-38s | Single glowing point labeled `0.999... = 1`. | **equation** |

### clip-math-5: Fibonacci Spirals in Nature

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Overhead sunflower center with clockwise (`21`) and counter-clockwise (`34`) spirals traced in teal. | **gauge** (timer) |
| 2 | 5-10s | Quick triptych: pinecone, pineapple scales, succulent rosette with Fibonacci numbers overlaid. | **spiral** |
| 3 | 10-15s | Animated seed bud emerging from a plant meristem. | **dynamic_scene** |
| 4 | 15-23s | Protractor rotating `137.5°` per seed; contrast with `90°` (4 spokes, wasted space). | **spiral** |
| 5 | 23-29s | Golden-angle packing filling the disk evenly, spirals emerging automatically. | **dynamic_scene** |
| 6 | 29-34s | Top-down plant stem showing leaves catching even sunlight rays. | **spiral** |
| 7 | 34-38s | Clean geometric sunflower fading to closing card. | **end_card** |

### clip-math-6: Why a Pizza Slice Folds Flat: Gauss's Theorem

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Illustrated pizza slice drooping, then snapping straight when folded into a U-curve. | **line_graph** |
| 2 | 5-10s | Side-profile of a flat floppy slice vs. folded rigid slice. | **compare** |
| 3 | 10-15s | Two perpendicular curvature arrows (`k₁` across, `k₂` along) overlaid on the slice. | **flow_chain** |
| 4 | 15-23s | `K = k₁ × k₂ = 0` floating above a flat paper/dough grid. | **equation** |
| 5 | 23-29s | As `k₁` curves into a U (`k₁ ≠ 0`), `k₂` is mathematically forced to stay `0` (straight line). | **line_graph** |
| 6 | 29-34s | Quick icons: corrugated cardboard cross-section, curved architectural shell roof. | **icon_burst** |
| 7 | 34-38s | Pizza slice folding along its crust, a curvature grid bending with it, then the end card. | **end_card** |

### clip-math-7: Euler's Identity: Five Constants in One Equation

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | `e^(iπ) + 1 = 0` glowing cleanly on a dark blueprint canvas. | **equation** |
| 2 | 5-10s | Five badges pop in: `e` (growth), `i` (imaginary), `π` (circles), `1`, `0`. | **icon_burst** |
| 3 | 10-15s | Focus zooms into `e^(iπ) = -1`. | **equation** |
| 4 | 15-23s | Complex plane with unit circle; vector at `(1, 0)` begins rotating counterclockwise. | **gauge** (timer) |
| 5 | 23-29s | `e^(iπ) = -1`: a dot sweeps a `180°` half-turn on the unit circle, then `+1` slides it onto `0`. | **equation** |
| 6 | 29-34s | Sine wave emerging from the rotating circle, linking to AC power & audio waveforms. | **waves** (travel) |
| 7 | 34-38s | Clean rotating vector fading into `e^(iπ) + 1 = 0`. | **layers** |

### clip-math-8: Folding Paper 42 Times Reaches the Moon

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Crisp white paper sheet folding repeatedly, shooting upward past clouds toward the Moon. | **space** (orbits) |
| 2 | 5-10s | `0.1 mm` caliper next to a paperback book comparison. | **dynamic_scene** |
| 3 | 10-15s | Earth and Moon with `384,400 km` span. | **space** (orbits) |
| 4 | 15-23s | Rapid scale milestones: `10 folds ≈ 10 cm` (hand), `20 folds ≈ 105 m` (skyscraper), `30 folds ≈ 107 km` (space). | **scale_ruler** |
| 5 | 23-29s | `42 folds = 0.1 mm × 2^42 ≈ 439,800 km`—towering past the Moon! | **equation** |
| 6 | 29-34s | Hockey-stick exponential curve overlaid with compound interest & chip-transistor icons. | **line_graph** |
| 7 | 34-38s | Linear dashed line vs. skyrocketing exponential curve. | **compare** |

### clip-math-9: Simpson's Paradox in Real Data

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Two scatter-plot clusters both sloping upward, while the overall dashed trendline slopes *downward*. | **line_graph** |
| 2 | 5-10s | Dashboard bar chart flipping direction when a "Group Breakdown" toggle is clicked. | **bars** |
| 3 | 10-15s | `Subgroups: A > B` vs. `Combined: B > A` paradox badge. | **compare** |
| 4 | 15-23s | Clean historical chart of UC Berkeley 1973 admissions: pooled bar vs. per-department bars. | **line_graph** |
| 5 | 23-29s | Big applicant bubbles in low-acceptance departments vs. small bubbles in easy ones, pulling the average down. | **compare** |
| 6 | 29-34s | Magnifying glass revealing `Confounding Variable` behind a summary chart. | **line_graph** |
| 7 | 34-38s | Split-subgroup scatter plot fading to title. | **dynamic_scene** |

### clip-math-10: Why Prime Numbers Guard Your Bank Account

| # | time | visual direction | animation |
|---|---|---|---|
| 1 | 0-5s | Browser HTTPS padlock opening into a cascade of glowing prime numbers (`2, 3, 5, 7, 11...`). | **lock_key** (send) |
| 2 | 5-10s | Online banking checkout screen protected by a geometric shield. | **dynamic_scene** |
| 3 | 10-15s | Question mark linking an elementary multiplication table to a data-center vault. | **lock_key** (send) |
| 4 | 15-23s | `Prime A (300 digits) × Prime B (300 digits)` snapping into `Product N (600 digits)` in `0.001s`. | **morph** |
| 5 | 23-29s | Reverse arrow `N → ? × ?` spinning endlessly with a supercomputer timer hitting billions of years. | **flow_chain** |
| 6 | 29-34s | `N = Public Lock` on the outside of a vault; `p, q = Private Key` tucked safely inside. | **equation** |
| 7 | 34-38s | Glowing prime-number vault door locking shut. | **lock_key** (send) |
