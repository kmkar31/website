#!/usr/bin/env python3
"""Generates the static portfolio site into the output dir given as argv[1]."""
import os, sys, html, json, re

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
M = "https://static.wixstatic.com/media/"
def img(id_): return M + id_
def sized(id_, mode, w, h):
    """Wix's documented URL transform: <url>/v1/<fill|fit>/w_,h_/file.<ext>. GIFs would lose nothing but risk their animation."""
    ext = id_.rsplit(".", 1)[1]
    return img(id_) if ext == "gif" else f"{img(id_)}/v1/{mode}/w_{w},h_{h}/file.{ext}"
def srcs(id_, mode, w, h):
    """src attributes; data-full lets site.js retry the original if the resized copy fails."""
    u = sized(id_, mode, w, h)
    return f'src="{u}"' + (f' data-full="{img(id_)}"' if u != img(id_) else "")

SITE = "Karthik Karumanchi"
LINKEDIN = "https://linkedin.com/in/kmkar31"
GITHUB = "https://github.com/kmkar31"
RESUME = "https://686e8b1f-e8dd-4e34-9c3c-5ccc4d7af65d.filesusr.com/ugd/84da68_6a1c4dc4a15a4d4389d6b6b6fa727665.pdf"
PROFILE = img("84da68_7ddf4665a50c46ddabbf0ea3eec595b2~mv2.jpg")

ICON_LI = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4V21H3zM9.5 9.75h3.8v1.54h.05c.53-1 1.82-2.05 3.75-2.05 4 0 4.75 2.63 4.75 6.05V21h-4v-5.1c0-1.22-.02-2.78-1.7-2.78-1.7 0-1.96 1.33-1.96 2.69V21h-4z"/></svg>'
ICON_GH = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 .5a11.5 11.5 0 0 0-3.64 22.41c.58.1.79-.25.79-.56v-2c-3.2.7-3.88-1.37-3.88-1.37-.52-1.33-1.28-1.68-1.28-1.68-1.04-.71.08-.7.08-.7 1.15.08 1.76 1.19 1.76 1.19 1.03 1.76 2.69 1.25 3.35.96.1-.75.4-1.25.73-1.54-2.55-.29-5.24-1.28-5.24-5.69 0-1.26.45-2.28 1.19-3.09-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.77 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.81 1.19 1.83 1.19 3.09 0 4.42-2.69 5.39-5.25 5.68.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 12 .5z"/></svg>'

# ---------------------------------------------------------------- projects
def fig(src, cap="", alt="", cls=""):
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    # equations and tables ("plain") stay untouched; the link always opens the original
    at = f'src="{img(src)}"' if "plain" in cls else srcs(src, "fit", 1440, 2880)
    return f'<figure class="{cls}"><a class="zoom" href="{img(src)}"><img {at} alt="{html.escape(alt or cap)}" loading="lazy" decoding="async"></a>{c}</figure>'

def row(*figs, cap=""):
    c = f'<p class="cap">{cap}</p>' if cap else ""
    return '<div class="fig-row">' + "".join(figs) + c + "</div>"

TEAM_OR_UNSTATED = {"raftar-formula-racing", "hasselhoff-submarine", "argus-mission", "tethered-nanosatellite"}  # JSON-LD: contributor, not sole author
START_HERE = "aerobraking-drl"  # listed first and marked "Start here": the page with the most substance (46 orbits, 1 km, method, result)

PROJECTS = [
 dict(slug="snake-robots", title="Gait-based Control of Modular Snake Robots", doc_title="Gait-based control of snake robots",
  thumb="84da68_68a480733b8146feb7ff1fad23072b9d~mv2.jpg", page_title="Snake Robots",
  desc="Gait-based, compliant controllers for modular snake robots, implemented in CMU’s Biorobotics Lab with the aim of crossing unknown terrain.",
  lead=f"""
<p>The hard part is coordinating a snake robot&rsquo;s many joints without heavy computation.</p>
{fig("84da68_a5113b3b20964268a2cdd86d62ae636d~mv2.png", alt="Snake robots project, image 1 of 3")}
""",
  body=f"""
{row(fig("84da68_e3c936de1b1a46ceb67595fe49cd0916~mv2.png", alt="Snake robots project, image 2 of 3"), fig("84da68_3757d950eb33495fa760ec4e52ce2fe4~mv2.png", alt="Snake robots project, image 3 of 3"))}
<p><a href="https://biorobotics.ri.cmu.edu/research/BiologicallyInspiredRobots.php">The lab’s research page on biologically inspired robots</a>.</p>
"""),
 dict(slug="argus-mission", title="ARGUS Mission", doc_title="ARGUS: orbit determination from Earth images",
  thumb="84da68_dc84e56af31f48c2975157ca1d0a7b58~mv2.jpg", page_title="ARGUS Mission",
  desc="A nanosatellite mission that aims to find its own position in low Earth orbit from images of the Earth, avoiding GPS export limits and costly ground stations.",
  lead=f"""
{fig("84da68_d561ef950eb448809236d27460e6052e~mv2.jpg", alt="ARGUS Mission project image")}
""",
  body=f"""
<p>Working from pictures would avoid GPS, which has export restrictions, and large ground stations, which are expensive.</p>
<!--plate-->
<p>See also <a href="tethered-nanosatellite.html">two CubeSats on a 500 m tether</a>.</p>
"""),
 dict(slug="quadrotor-landing", title="Quadrotor Landing on an Unstable Mobile Platform",
  doc_title="Quadrotor landing on a moving platform",
  thumb="84da68_3767353ce606470db6978bad6b77b7f3~mv2.jpg", page_title="Quadrotor Landing",
  desc="A CrazyFlie quadrotor lands on a moving Tumbller robot with model predictive control. One landing at the 0.38 m/s top speed: 5.6 s, 2.5 cm error.",
  lead=f"""
{fig("84da68_3767353ce606470db6978bad6b77b7f3~mv2.jpg", "Tumbller with the small landing pad (left) and the CrazyFlie (right)", "Project hardware: CrazyFlie drone and Tumbller landing platform")}
""",
  body=f"""
<h2>Landing on a moving deck</h2>
<p>Autopilots cope with steady conditions. Wind or an unsteady landing platform can defeat them, and then a person has to step in. The test case here is a quadrotor (the CrazyFlie) landing on a two-wheeled platform (the Tumbller) while the platform follows a trajectory, a stand-in for a ship&rsquo;s deck in rough seas.</p>
<h2>Search, then land</h2>
<p>The CrazyFlie&rsquo;s maneuver had two phases, search and land, each with its own high-level model predictive controller to track the landing platform. A finite state machine picked the phase and set its objectives.</p>
<p>On the Tumbller, a second controller handled disturbance rejection so it could follow its trajectory. The CrazyFlie was sent the Tumbller&rsquo;s position as it drove, but not the trajectory in advance, so a trajectory-prediction routine let it maneuver in anticipation.</p>
<!--plate-->
<h2>Two pads</h2>
<p>The control algorithm was tested with two landing pads mounted on the Tumbller, a smaller and a larger one.</p>
<p>The small pad caused 30% less platform instability than the large one. With it, landing success was 100% as long as the platform was stable and moving slower than 0.25 m/s. At the platform&rsquo;s top speed of 0.38 m/s, the drone completed a successful landing in 5.6 s with a position error of 2.5 cm.</p>
<p>The large pad was tested at 0.18 m/s on the same 0.8 m circle. Its significant platform instability made the position estimates fluctuate, which hurt the CrazyFlie&rsquo;s accuracy and the controller&rsquo;s performance.</p>
{fig("84da68_c0b0953450704f3ab136ef72e2d63fad~mv2.jpg", "Smaller landing pad (left) and the larger landing pad (right)", "Two landing pads to compare the effect of instability")}
<p>For quadrotor modeling rather than landing, see <a href="quadrotor-sysid.html">grey-box system identification</a>.</p>
"""),
 dict(slug="raftar-formula-racing", title="Raftar Formula Racing", doc_title="Raftar Formula Racing: electric Formula SAE car",
  thumb="84da68_2f4866a7d377424f8b71ef3d12529617~mv2.jpg", page_title="Raftar Formula Racing",
  desc="Raftar Formula Racing, IIT Madras: 40+ students built and raced an electric Formula SAE car; podium at Formula Bharat 2023.",
  lead=f"""
<p>The team of 40+ students designs, builds, tests and races its car at Indian and European competitions.</p>
<p>My part was modeling, designing and manufacturing the RFR23&rsquo;s suspension and brakes, and I captained the team in my senior year.</p>
{row(fig("84da68_6dc1a48fd9e240f18c13004eedbfb4b1~mv2.webp", alt="Raftar Formula Racing, image 1 of 2"), fig("84da68_601857af9385447db7042112e16c3e30~mv2.png", alt="Raftar Formula Racing, image 2 of 2"))}
""",
  body=f"""
<p>Read more on the <a href="https://www.raftariitm.com/">Raftar Formula Racing website</a>.</p>
"""),
 dict(slug="hasselhoff-submarine", title="Hasselhoff Submarine", doc_title="Hasselhoff Submarine: four thrusters and a joystick",
  thumb="84da68_c24e062c23de44129b5ec12fadd6e607~mv2.webp", page_title="Hasselhoff Submarine",
  desc="A mini submarine with four BLDC thrusters and a joystick remote: the player has 99 seconds to drive it onto an IR target.",
  lead=f"""
{row(fig("84da68_c24e062c23de44129b5ec12fadd6e607~mv2.webp", alt="The Hasselhoff submarine"), fig("84da68_ffefc35738fe40f5a4bca7df529d1fd3~mv2.webp", alt="Remote controller for the Hasselhoff submarine"), cap="The submarine and its remote control.")}
""",
  body=f"""
<p>The Hasselhoff Bot is named for David Hasselhoff’s cameo in the 2004 SpongeBob Movie, where he is the last “vehicle” that carries SpongeBob and Patrick back to Bikini Bottom.</p>
<h2>How a round goes</h2>
<ol class="round">
<li><b>Waiting</b> <span>The submarine spins in place and the remote flashes LEDs, waiting for a player.</span></li>
<li><b>Go</b> <span>The player moves the joystick. The sub switches to drive mode and the 99 seconds start. The throttle and steering joysticks control planar motion; the target depth knob controls depth.</span></li>
<li><b>On target</b> <span>Once the sub is over the target, a blue light illuminates.</span></li>
<li><b>Landing</b> <span>The player &ldquo;lands&rdquo; on the target. The score is how fast they got there.</span></li>
<li><b>Resurface</b> <span>The sub comes back up and returns to waiting.</span></li>
</ol>
<h2>Design</h2>
<dl class="ruled parts">
<div><dt>Thrusters</dt><dd>Four, all waterproof and driven by BLDC motors, arranged radially: two for planar control, two for ballast.</dd></div>
<div><dt>Power</dt><dd>A 4s1p 5000 mAh 21700 battery pack for the motors.</dd></div>
<div><dt>Compute</dt><dd>STM32 microcontroller, on both the submarine and the remote.</dd></div>
<div><dt>Link</dt><dd>SPI, for all communications.</dd></div>
<div><dt>Sensors</dt><dd>Depth sensor and IR receiver on the submarine.</dd></div>
<div><dt>Sealing</dt><dd>Gaskets and circumferentially arranged bolts. Electrical connections pass through Deutsch and MPT connectors to prevent leaks.</dd></div>
</dl>
{row(fig("84da68_4da2e6bf703d4ee48e1d1b202fe5389c~mv2.png", alt="Submarine external CAD schematic"), fig("84da68_a88077295ae7480ab3fc1653ff780517~mv2.png", alt="Submarine internal CAD schematic"), cap="Submarine CAD (external and internal schematics)")}
<h2>State machine</h2>
<p>The submarine, remote and communications all operate on state machines where events are handled by linked lists. The remote uses a non-preemptive scheduler to add events to the linked list. Every command generated by the remote is sent to the submarine via SPI. Each SPI message is acknowledged by the submarine with an 8 bit submarine state which includes flags for target detection, land completion and sub status.</p>
{fig("84da68_bbba3759dc9948c88def0894c224682d~mv2.png", "Submarine state machine", "Submarine state machine logic")}
<h2>Testing</h2>
<p>The submarine proved waterproof when submerged in a 50 gal tub of water. In that small space it ran through its states and demoed a full round. Due to access limitations, the submarine has not yet been tested in a large body of water.</p>
{fig("84da68_df211b32362e4065ac840ce55d646095f000.jpg", "The sub being driven around in a 50 gal tub, commanded to spin in a circle using only a steering input", "Submarine testing in a tub", "narrow")}
<h2>Code</h2>
<p><a href="https://github.com/scott-wade/hasselhoff-bot">Source code on GitHub (scott-wade/hasselhoff-bot)</a></p>
"""),
 dict(slug="aerobraking-drl", title="Deep Reinforcement Learning for Aerobraking Maneuvers",
  doc_title="Mars aerobraking with deep reinforcement learning",
  page_title="Aerobraking",
  desc="A PPO agent picks the burns during aerobraking at Mars and brings the apoapsis to its 4906 km target within 46 orbits in simulation.",
  lead=f"""
{fig("84da68_fcee06d18ae44b0d83cb16d7137cc758~mv2.png", "An aerobraking maneuver: one insertion burn, then repeated drag passes.", "Aerobraking maneuver definition")}
""",
  body=f"""
<h2>Aerobraking at Mars</h2>
<p>An insertion burn first captures the spacecraft from its hyperbolic arrival path into a large ellipse. Aerobraking then shrinks that ellipse using the planet&rsquo;s atmosphere, one drag pass through periapsis (the orbit&rsquo;s near point) at a time, until the apoapsis (the far point) reaches the target; further burns then lift the periapsis back out of the atmosphere.</p>
<p>Current methods rely on human decisions and continuous ground station monitoring, both slowed by interplanetary distances. This project uses a Proximal Policy Optimization (PPO) agent for lightweight control onboard, aiming to aerobrake faster and on less fuel.</p>
<h2>Thirteen possible burns</h2>
<p>Building on <a href="https://doi.org/10.2514/6.2022-2497">Falcone et al.</a>, the agent flies a simulation of the Mars Odyssey orbit insertion mission. The spacecraft&rsquo;s state is given by the orbital elements of its current orbit: apoapsis radius, periapsis altitude, inclination, AOP (argument of periapsis) and RAAN (right ascension of the ascending node). The action space is a set of thirteen &Delta;Vs that can be applied at each apoapsis: negative ones lower the periapsis, positive ones raise it.</p>
<div class="notches" role="group" aria-label="Action space: the thirteen burns the agent can pick"><div><p>Lower periapsis, more drag</p><ul><li>&minus;1.0</li><li>&minus;0.5</li><li>&minus;0.3</li><li>&minus;0.2</li><li>&minus;0.1</li><li>&minus;0.05</li></ul></div><div class="zero"><b>0</b> <span>no burn</span></div><div><p>Raise periapsis, less drag</p><ul><li>0.05</li><li>0.1</li><li>0.2</li><li>0.3</li><li>0.5</li><li>1.0</li></ul></div></div>
<p>Every episode starts at an apoapsis radius of 10038 km and ends on one of three conditions:</p>
<ol class="ends">
<li>The apoapsis radius comes down to the 4906 km target.</li>
<li>The periapsis altitude falls below 85 km, below which it is bound to crash into the planet&rsquo;s surface.</li>
<li>The periapsis altitude exceeds 135 km, beyond which atmospheric drag is negligible.</li>
</ol>
<h2>A neural-network stand-in for the physics</h2>
<p>Falcone et al. simulated their agent on a high-fidelity physics-based simulator. Due to the complex physics involved, the authors required a training time of 1 week on a 50 core cluster. To reduce training time, a neural-network-based system model was trained on the results of the physics-based simulator. The trained model was accurate to within 1 km of the physics-based results.</p>
{fig("84da68_145f9899d7964da680e9f15253708b4f~mv2.png", "The neural-network model of the spacecraft physics. The red lines represent the physics-based model and the green lines represent the NN model.", "Neural-network-based state-space model")}
<h2>The PPO agent</h2>
<h3>Reward</h3>
<p>The reward combines a continuous term, given at every step, with a terminal one, given when the episode ends. The agent is penalized on the normalized distance to the target and the magnitude of the action used.</p>
{row(fig("84da68_5c0cf947947a4c6ba2791e7929a9c20f~mv2.png", alt="Equation for the continuous reward, given at every step: a penalty on the normalized distance to the target apoapsis and on the magnitude of the action used", cls="plain"), fig("84da68_01116cd2a7d14a4fa1a629570e846f90~mv2.png", alt="Equation for the terminal reward, given when the episode ends (the three termination conditions listed above)", cls="plain"))}
<h3>Policy</h3>
<p>The policy was represented by a neural network with 4 hidden layers and 512 hidden neurons per layer. The policy took the current state as input and gave the softmax-probabilities of each action in the action space. An action was randomly sampled weighted by these probabilities and applied on the system. Policy updates were clipped to 0.2 to maintain the sampling assumptions.</p>
<h3>Training run</h3>
<p>The PPO agent trained for 1.1 million steps, with a batch size of 512 steps. One step is an action at the apoapsis, a drag pass and the return to the new apoapsis. The average episodic return levels off around +5 after 200,000 steps, and the trained agent&rsquo;s terminal error was 8.4 km.</p>
{row(fig("84da68_65c1b9f82d1540bc88334b9aa0353d12~mv2.png", cap="Average episode length (number of propulsive maneuvers) over training steps.", alt="PPO agent episode length over training steps"), fig("84da68_2b92e643d56c4d3b9b831220e5c674b5~mv2.png", cap="Average episodic return over training steps.", alt="PPO agent average episodic return over training steps"))}
<h2>Target reached in 46 simulated orbits</h2>
<p class="result-line">On the physics-based simulator, the burns the agent chose bring the spacecraft from a 10038 km apoapsis to its 4906 km target within <strong>46 orbits</strong>.</p>
<!--result-plate-->
{fig("84da68_510b1aad89ee43d491ea928d05b0d143~mv2.png", "The burns chosen by the PPO agent, replayed on the physics-based simulator.", "PPO agent validation over physics-based simulator")}
<p>Once trained, the agent mostly picks actions at or near 0, meaning little or no burn, in line with the goal of saving fuel.</p>
{fig("84da68_2993bc0429fb432699aadf033f971d08~mv2.png", "Action-use space: the average number of times an action is used across a maneuver.", "PPO agent action selection frequency")}
<h3>Against traditional methods</h3>
{fig("84da68_601bc70e80684a3b8e8979739a3a03c8~mv2.png", "Comparison of traditional and RL-based methods.", "Figure comparing traditional aerobraking methods with the reinforcement-learning approach", "plain")}
"""),
 dict(slug="tethered-nanosatellite", title="Dynamics and Control of Tethered Nanosatellites", doc_title="Dynamics and control of tethered nanosatellites",
  thumb="84da68_2cd876c1e7e74e7a8fb302ba48d8acb0~mv2.png", page_title="Tethered Nanosatellite",
  desc="Two CubeSats on a 500 m electrodynamic tether, designed to lower their own orbit without propellant, as a demonstration for clearing space debris.",
  lead=f"""
{fig("84da68_2cd876c1e7e74e7a8fb302ba48d8acb0~mv2.png", "3U mother satellite (left) and the 1U daughter satellite (right).", "Mother and daughter nanosatellites")}
""",
  body=f"""
<h2>The tethered pair</h2>
<p>The motive is debris. In Kessler syndrome, collisions make debris that causes more collisions, until orbits become unusable (IEEE Spectrum: <a href="https://spectrum.ieee.org/weve-already-passed-the-tipping-point-for-orbital-debris">We&rsquo;ve Already Passed the Tipping Point for Orbital Debris</a>).</p>
<p>Clearing debris with rockets is expensive, because all the propellant has to be carried up from Earth. An electrodynamic tether (EDT) uses the Earth&rsquo;s magnetic field and its outer atmosphere instead. This pair is a demonstration and lowers only its own orbit.</p>
<p>A thin aluminum tether joins the two CubeSats. As the tether moves through the Earth&rsquo;s magnetic field, a voltage builds up along it. A Spindt array on the 1U satellite emits electrons and the ionosphere closes the circuit, so a current flows. The magnetic field then puts a Lorentz force on that current-carrying tether. The force opposes the motion and takes energy out of the orbit, so the orbit keeps shrinking until the satellites burn up in the atmosphere.</p>
<!--pair-plate-->
<p>Prior to launch, the 1U “daughter” satellite is housed within the 3U “mother” satellite. Once in orbit, a pin-puller mechanism generates an impulse, separates the two satellites and extends the tether.</p>
<h2>Libration, power and heat</h2>
<p>Gravity pulls slightly harder on the lower satellite, which tends to hold the tether upright. When disturbed, the tether swings about that line (libration). B-dot control, acting through magnetorquers, damped the swing. A magnetorquer board passes current through solenoids, whose magnetic fields interact with the Earth&rsquo;s field to create torques.</p>
<p>A simulation of the satellite in orbit estimated the solar power reaching its panels, for the design of the satellite and its electronics. The thermal profile was calculated too, to protect those electronics from failure.</p>
"""),
 dict(slug="quadrotor-sysid", title="Grey-box System Identification of Quadrotors", doc_title="Grey-box system identification of quadrotors",
  thumb="84da68_723a55c38d2b4c018aaa96108c047e1b~mv2.png", page_title="Grey-box System Identification",
  desc="A physics-based quadrotor model with four unknown coefficients, fitted from hover and sinusoidal-rotation tests.",
  lead=f"""
<p>The model takes a quadrotor&rsquo;s rotor power inputs and local rotation angles and works out its displacement in the global frame. Propeller theory, 3D rotations and Lagrangian mechanics set its form.</p>
{fig("84da68_6df0228202e74535a5f452c999309ba2~mv2.png", "Local and global frames of reference in a quadrotor", "Quadrotor axis system")}
""",
  body=f"""
<p>A model built only from physics assumes an ideal interaction between system and environment that rarely exists, and can still be too heavy to compute. A model built only from recorded data can pick up relationships between variables that the physics does not support. Grey-box identification takes from both: build a symbolic physics-based model, then fit test data to it.</p>
<h2>The symbolic model</h2>
{row(fig("84da68_b6c64d60aa0c44b19ef20fe814c32e4e~mv2.png", alt="Translational dynamics", cls="plain"), fig("84da68_72654718edb04cd1924bca0ff0f755df~mv2.png", alt="Rotational dynamics", cls="plain"), cap="Physics-based symbolic system model. V represents the system bus voltage and the P’s are individual %PWM inputs to the rotors.")}
<h2>The tests</h2>
<dl class="ruled unknowns">
<div><dt>C<sub>t</sub></dt><dd>Hover: find where rotor thrust balances the drone&rsquo;s weight, and record the power input to each rotor.</dd></div>
<div><dt>C<sub>roll</sub><br>C<sub>pitch</sub><br>C<sub>yaw</sub></dt><dd>One sinusoidal rotation test per axis. The global displacements are recorded and the corresponding accelerations calculated.</dd></div>
</dl>
{row(fig("84da68_70750168931845fd892e43d1dc83aeea~mv2.png", cap="Thrust coefficient estimation", alt="Thrust coefficient estimation"), fig("84da68_8ee9aca3e5634025b98b8b4e406feff2~mv2.png", cap="Roll coefficient estimation", alt="Roll coefficient estimation"))}
{row(fig("84da68_6ea167d03a7740e7bbd4c7df13191557~mv2.png", cap="Pitch coefficient estimation", alt="Pitch coefficient estimation"), fig("84da68_4e0bfc31b3dd4d1095e207905b2e2d50~mv2.png", cap="Yaw coefficient estimation", alt="Yaw coefficient estimation"))}
<h2>Final model</h2>
<p>With the four coefficients fitted, the system model is:</p>
{fig("84da68_39971515bfcb45c592a26725ba55f972~mv2.png", alt="Resultant system model", cls="plain")}
"""),
 dict(slug="assistive-tricycle", title="Design of an Assistive Tricycle", doc_title="Assistive tricycle for riders with one working leg",
  thumb="84da68_05d5033f23aa415484de4567ce426e30~mv2.png", page_title="Assistive Tricycle",
  desc="A tricycle for riders with one working leg, designed for 12 km/h on an elliptical four-bar path, checked with ANSYS FEA.",
  lead="",
  body=f"""
<p>The tricycle has to:</p>
<ol>
<li>Be pedaled with one leg at 12 km/h.</li>
<li>Stay affordable and durable.</li>
<li>Be easy to assemble and repair at a standard bicycle repair shop.</li>
<li>Be narrow enough to maneuver in small streets.</li>
<li>Withstand the bumps and potholes common on Indian roads.</li>
</ol>
{fig("84da68_6b1eba26356441ba8754b5b6ca57f636~mv2.png", alt="Design mind map")}
<h2>Pedaling mechanism</h2>
<p>A design flowchart analysis showed that the pedaling mechanism mattered most.</p>
<p>Indian anthropometric data and user studies gave the maximum knee force and range of motion. Traditional circular sprockets exceed the knee&rsquo;s range of motion (ROM), which can cause discomfort. The answer was an elliptical pedaling mechanism built on a four-bar linkage.</p>
{row(fig("84da68_b99313c890554ddeb385961db61fb0d3~mv2.gif", "Knee ROM with a circular sprocket mechanism", "Circular mechanism knee angle range"), fig("84da68_c2791845e11147b8b6adb5e2f6066969~mv2.gif", "Knee ROM with the proposed elliptical mechanism", "Elliptical mechanism knee angle range"))}
<p>A grid search tuned the four-bar link lengths within Grashof&rsquo;s criterion. A sprocket ratio of 2 brought the required force down to acceptable levels. The cadence is slightly faster than with a circular mechanism but stays within user study parameters.</p>
<h2>Seat and flywheel</h2>
<p>Knee range of motion depends on the horizontal position of the seat as well as its height, so the seat adjusts both ways to fit a wide range of users.</p>
<p>With only one leg pedaling, a flywheel built into the mechanism releases stored energy during the latter half of the pedaling cycle.</p>
<h2>Strength checks</h2>
<p>ANSYS FEA simulations put all components through fatigue, 3g bump and 2g torsional loading. The parts were then assembled in Autodesk Inventor, and production and assembly drawings were prepared.</p>
{row(fig("84da68_f4c07fc4120945f79eb0202dc25ff55f~mv2.jpg", alt="FEA deformation of the frame, first of three load cases"), fig("84da68_56c3a8aea23f456bb6afb1afa16f520a~mv2.jpg", alt="FEA deformation of the frame, second of three load cases"), fig("84da68_63b44453b60d4b4284c1febb4993a751~mv2.jpg", alt="FEA deformation of the frame, third of three load cases"), cap="Frame deformation in static, 3g bump and 2g torsional loading.")}
<p>The rear sprocket adapter does three jobs: it acts as a rear brake rotor, transmits power from the rear sprocket to the driveshafts, and works as a flywheel.</p>
{row(fig("84da68_fe921c32beae496d840313b6092b718f~mv2.jpg", cap="Deformation of the rear sprocket adapter.", alt="FEA of the rear sprocket adapter: deformation"), fig("84da68_e3bc0775e7db4eab8ceca22bc1747f54~mv2.jpg", cap="Stress on the rear sprocket adapter.", alt="FEA of the rear sprocket adapter: stress"))}
"""),
]
# listed by how much evidence the page itself shows, thinnest last
ORDER = [START_HERE, "quadrotor-landing", "raftar-formula-racing", "snake-robots", "hasselhoff-submarine", "tethered-nanosatellite", "quadrotor-sysid", "assistive-tricycle", "argus-mission"]
assert sorted(ORDER) == sorted(p["slug"] for p in PROJECTS)
PROJECTS.sort(key=lambda p: ORDER.index(p["slug"]))


# ---------------------------------------------------------------- authored plates (line art drawn from facts already on each page)
import math
def _orbits():
    """Planet at a focus; every orbit shares one periapsis inside the atmosphere and drag pulls the apoapsis in."""
    focus, peri = 140, 102
    rp = focus - peri
    es = ""
    for k, apo in enumerate((380, 320, 265, 220)):
        a = (apo - peri) / 2                      # semi-major axis
        b = math.sqrt(rp * (2 * a - rp))          # semi-minor axis for that periapsis
        es += f'<ellipse cx="{peri+a:g}" cy="100" rx="{a:g}" ry="{b:.1f}"{" class=\"acc\"" if k == 0 else ""}/>'
    return f'<circle cx="{focus}" cy="100" r="30" class="paper"/><circle cx="{focus}" cy="100" r="42" class="dash"/>{es}'
PLATES = {
 "quadrotor-landing": ('<circle cx="240" cy="100" r="70" class="dash"/><circle cx="240" cy="100" r="3" class="fill"/><text x="240" y="130" text-anchor="middle">origin</text><rect x="283" y="46" width="30" height="30" class="paper acc" transform="rotate(35 298 61)"/><path d="M80 40l70 38 80 20" class="dash"/><path d="M70 40h20M80 30v20" class="thick"/><text x="14" y="18">CrazyFlie start (random)</text><text x="318" y="104">0.8 m circle</text><text x="326" y="58">Tumbller</text>',
   "Top view of the test: the Tumbller drives a 0.8 m circle at 0.38 m/s while the CrazyFlie flies from a random start to the origin and then tracks the Tumbller.", "Circular platform path with a quadrotor approaching from a random start"),
 "aerobraking-drl": (_orbits(),
   "Each pass through the upper atmosphere shrinks the orbit. The agent picks the burns that bring it to the target in 46 orbits.", "Elliptical orbits around an off-center planet, sharing one low point in the atmosphere while the far side shrinks"),
}
def _result_orbits():
    """Start and target ellipse. Focus is the planet's centre and the two apoapsis distances keep the 10038 : 4906 ratio;
    the shared periapsis, planet and atmosphere are only illustrative, hence "not to scale"."""
    focus, planet, rp, air, start = 62, 30, 42, 52, 180
    target = start * 4906 / 10038
    def orbit(ra, extra=""):
        a = (ra + rp) / 2
        return f'<ellipse cx="{focus - rp + a:.1f}" cy="100" rx="{a:.1f}" ry="{math.sqrt(rp * ra):.1f}"{extra}/>'
    xs, xt = focus + start, focus + target
    return (f'<circle cx="{focus}" cy="100" r="{planet}" class="paper"/><circle cx="{focus}" cy="100" r="{air}" class="dash"/>'
            f'<path d="M{focus} 100H{xs}" class="dash"/>{orbit(start)}{orbit(target, ' class="acc"')}<circle cx="{focus}" cy="100" r="3" class="fill"/>'
            f'<text x="{focus}" y="118" text-anchor="middle">Mars</text>'
            f'<path d="M14 2L{focus - air * .707:.1f} {100 - air * .707:.1f}"/><text x="6" y="-8">atmosphere</text>'
            f'<circle cx="{xs}" cy="100" r="4" class="fill"/><circle cx="{xt:.1f}" cy="100" r="4" class="fill"/>'
            f'<path d="M{xs} 100L262 62h8"/><path d="M{xt:.1f} 100L262 158h8"/>'
            '<text x="276" y="56">start: apoapsis</text><text x="276" y="78">10038 km</text>'
            '<text x="276" y="152">target: apoapsis</text><text x="276" y="174">4906 km</text>')
PLATES["aerobraking-result"] = (_result_orbits(),
  "Not to scale, except that the two apoapsis distances from the planet\u2019s center are in proportion.",
  "Two ellipses around Mars sharing a low point in its atmosphere: the starting orbit, apoapsis 10038 km, and the smaller target orbit, apoapsis 4906 km")
VIEWBOX = {"aerobraking-result": "0 -28 480 228",
           "quadrotor-landing": "0 -12 480 200"}  # equal margins above the label and below the circle; others are 480 by 200
PLATES["tether-pair"] = (
  '<path d="M126 100H226M254 100H378" class="thick"/><path d="M220 112l12-24M248 112l12-24"/>'
  '<rect x="36" y="85" width="90" height="30" class="paper"/><path d="M66 85v30M96 85v30" class="dash"/><rect x="378" y="85" width="30" height="30" class="paper"/>'
  '<path d="M408 100h44" class="dash"/><path d="M444 94l8 6-8 6"/>'
  '<path d="M170 92V46M162 56l8-10 8 10"/><path d="M310 108v46M302 144l8 10 8-10" class="acc"/>'
  '<path d="M36 170v16M408 170v16M36 178H190M290 178H408"/>'
  # current runs from the 1U to the 3U (electrons leave at the 1U); field into the page, so I x B points against the motion
  '<path d="M356 82H280M290 75l-10 7 10 7"/><circle cx="232" cy="36" r="10"/><path d="M225 29l14 14M239 29l-14 14"/>'
  '<text x="318" y="68" text-anchor="middle">current</text><text x="250" y="41">Earth\u2019s field</text>'
  '<text x="170" y="34" text-anchor="middle">motion</text><text x="310" y="142" text-anchor="end" dx="-14">magnetic force</text>'
  '<text x="81" y="140" text-anchor="middle">3U mother</text><text x="414" y="140" text-anchor="middle">1U daughter</text>'
  '<text x="472" y="76" text-anchor="end">electrons</text><text x="240" y="184" text-anchor="middle">500 m</text>',
  "The current in the tether meets the Earth\u2019s magnetic field, here pointing into the page, and the force that results points against the motion. "
  "Not to scale. Gravity tends to hold the real tether upright; which satellite flies lower is not shown.",
  "A 3U satellite and a 1U satellite joined by a 500 m tether. The 1U emits electrons and current flows along the tether toward the 3U. With the Earth\u2019s magnetic field into the page, the force on the tether points opposite to the direction of motion")
PLATES["argus-mission"] = (
  '<circle cx="130" cy="100" r="48" class="paper"/><circle cx="130" cy="100" r="78" class="dash"/>'
  '<rect x="190" y="54" width="15" height="15" class="paper" transform="rotate(-30 197.5 61.5)"/>'
  '<path d="M197.5 61.5L157.5 60.7M197.5 61.5L177.8 95.8" class="dash"/><path d="M157.5 60.7A48 48 0 0 1 177.8 95.8" class="thick acc"/>'
  '<path d="M180 96L226 122"/>'
  '<text x="130" y="105" text-anchor="middle">Earth</text><text x="232" y="48">nanosatellite</text><path d="M212 54L228 44"/>'
  '<text x="232" y="132">picture of the Earth</text><text x="232" y="170">where am I?</text>',
  "The mission aims to work out its position in low Earth orbit from pictures of the Earth, without GPS or a large ground station. Not to scale.",
  "A nanosatellite in orbit around the Earth, looking down at a patch of the planet's surface")
def feature_thumb(p):
    """Home's first row: the authored drawing. Its page's lead picture explains a term and is not his result, and a drawing needs no request."""
    return f'<span class="thumb plate-thumb plate" data-cap="Orbits shrinking around Mars &middot; not to scale"><svg viewBox="92 -2 298 204" aria-hidden="true">{PLATES[p["slug"]][0]}</svg></span>'

def plate(slug):
    svg, cap, label = PLATES[slug]
    return f'<figure class="plate p-{slug}"><svg viewBox="{VIEWBOX.get(slug, "0 0 480 200")}" role="img" aria-label="{html.escape(label)}">{svg}</svg><figcaption><b>Drawing</b> {html.escape(cap)}</figcaption></figure>'

# ---------------------------------------------------------------- redesign layout
META = {
 "snake-robots": dict(teaser="Compliant gaits on modular snake robots", tags=["Robotics", "Controls"], row="I implemented compliant, gait-based controllers on modular snake robots, with the aim of crossing unknown terrain.", tldr="I implemented compliant, gait-based controllers on modular snake robots in Prof. Howie Choset’s Biorobotics Lab at CMU, with the aim of crossing unknown terrain.",
   results=[]),
 "argus-mission": dict(teaser="Aims to find its position from pictures of the Earth", tags=["Space"], tldr="A nanosatellite mission that aims to work out where it is in low Earth orbit from pictures of the Earth.",
   results=[]),
 "quadrotor-landing": dict(teaser="Landing a drone on a robot driving in a circle", tags=["Robotics", "Controls"], tldr="Landed a CrazyFlie on a Tumbller balancing robot driving in a circle, with model predictive control and a state machine.",
   stamp='Landed at 0.38 <span class="unit">m/s</span>',
   results=[("Landing success, small pad", "100% with the platform stable and under 0.25 m/s"), ("At 0.38 m/s (top speed)", "A successful landing: 5.6 s, 2.5 cm error")]),
 "raftar-formula-racing": dict(teaser="Podium, Formula Bharat 2023", tags=["Build"], tldr="The RFR23, IIT Madras’s first electric Formula SAE car, which took a podium at Formula Bharat 2023.",
   row="My part on IIT Madras’s first electric Formula SAE car: suspension and brakes. I captained the team in my senior year.",
   stamp="Podium, Formula Bharat 2023", results=[]),
 "hasselhoff-submarine": dict(teaser="You get 99 seconds to drive it onto an IR target", tags=["Robotics", "Build"], tldr="A mini submarine you steer with a joystick remote, to find an infrared target at the bottom of the tank and land on it.",
   row="You get 99\u00a0seconds to steer a four-thruster mini submarine onto an infrared target. It is named for David Hasselhoff’s cameo in the 2004 SpongeBob Movie.",
   stamp="Tested in a 50 gal tub",
   results=[("Thrusters", "4 BLDC"), ("Time allowed", "99 seconds")]),
 "aerobraking-drl": dict(teaser="Reaches its target in 46 simulated orbits", tags=["Space", "Controls"], tldr="Trained a reinforcement-learning (PPO) agent to pick the burns for aerobraking at Mars. It learned on a neural-network model of the physics. Replayed on the physics-based simulator, the burns it chose still reached the target.",
   stamp="46 simulated orbits", results=[("Simulated orbits to target", "46"), ("Agent’s final error, training", "8.4 km")]),
 "tethered-nanosatellite": dict(teaser="500 m of tether, no propellant", tags=["Space", "Controls"], tldr="Two CubeSats on a 500 m tether, designed to pull down their own orbit without propellant, as a demonstration for clearing debris.",
   facts_head="Design", results=[("Tether", "500 m"), ("Satellites", "3U + 1U CubeSat")]),
 "quadrotor-sysid": dict(teaser="Four coefficients, fitted from hover and rotation tests", tags=["Robotics", "Controls"], tldr="A physics-based quadrotor model with four unknown coefficients, which I fitted from hover and sinusoidal-rotation tests.",
   row="I fitted a physics-based quadrotor model from hover and sinusoidal-rotation tests.",
   results=[]),
 "assistive-tricycle": dict(teaser="For riders with one working leg", tags=["Build"], tldr="A tricycle for riders with one working leg. The pedals follow an elliptical four-bar path so the knee stays within its range of motion.",
   facts_head="Design", results=[("Target speed", "12 km/h"), ("Sprocket ratio", "2"), ("Checked with", "ANSYS FEA")]),
}
FILTERS = ["Robotics", "Controls", "Space", "Build"]

# fonts are served from the repo (assets/fonts, SIL OFL), so readers and tools/check.py see the same type
FONTS = "".join(f'<link rel="preload" href="assets/fonts/{n}.woff2" as="font" type="font/woff2" crossorigin>' for n in ("dm-serif-display-latin-400-normal", "source-serif-4-latin-400-normal"))
_LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
_GREEK = "U+0370-0377,U+037A-037F,U+0384-038A,U+038C,U+038E-03A1,U+03A3-03FF"
FACES = "".join(f'@font-face{{font-family:"{fam}";font-style:{st};font-weight:{wt};font-display:swap;src:url(fonts/{f}.woff2) format("woff2");unicode-range:{rng}}}\n' for fam, st, wt, f, rng in [
    ("DM Serif Display", "normal", 400, "dm-serif-display-latin-400-normal", _LATIN),
    ("Source Serif 4", "normal", 400, "source-serif-4-latin-400-normal", _LATIN),
    ("Source Serif 4", "italic", 400, "source-serif-4-latin-400-italic", _LATIN),
    ("Source Serif 4", "normal", 600, "source-serif-4-latin-600-normal", _LATIN),
    ("Source Serif 4", "normal", 400, "source-serif-4-greek-400-normal", _GREEK)])
# Times New Roman (or its metric twin) resized to each web face, so little moves when the font arrives
FACES += "".join(f'@font-face{{font-family:"{fam}";src:local("Times New Roman"),local("Liberation Serif");size-adjust:{sa}%;ascent-override:{asc}%;descent-override:{desc}%;line-gap-override:0%}}\n' for fam, sa, asc, desc in [
    ("DM Serif fallback", 109.5, 94.6, 30.6), ("Source Serif fallback", 117.4, 88.3, 28.5)])
FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%23d9a441'/%3E%3Crect x='2' y='2' width='60' height='60' fill='none' stroke='%232b2118' stroke-width='4'/%3E%3Ctext x='32' y='46' font-family='Georgia,serif' font-size='40' fill='%232b2118' text-anchor='middle'%3EK%3C/text%3E%3C/svg%3E"
ARROW = '<svg class="arrow" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M5 12h14M13 6l6 6-6 6"/></svg>'
SUN = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="2"/><path stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
MOON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg>'

# Break points for long heading words. They only act at large reader font sizes (hyphens:manual under 19em).
BREAKS = ["Rein|force|ment", "Aero|brak|ing", "Ma|neu|vers", "Iden|ti|fi|ca|tion", "Nano|satel|lites", "Quad|ro|tors", "Quad|ro|tor",
          "Con|trol", "Mod|u|lar", "Dynam|ics", "Un|sta|ble", "Plat|form", "Land|ing", "For|mula", "Rac|ing", "Hassel|hoff",
          "Sub|ma|rine", "Assis|tive", "Tri|cycle", "Learn|ing", "Karu|manchi", "Mis|sion"]
def soft(title):
    t = html.escape(title)
    for w in BREAKS:
        t = re.sub(r"\b" + w.replace("|", "") + r"\b", w.replace("|", "&shy;"), t)
    return t

def chips(tags): return "".join(f'<span class="chip">{t}</span>' for t in tags)

BASE = "https://kmkar31.github.io/website/"
OG_V = 320
OG = (BASE + f"assets/og.png?v={OG_V}", "Karthik Karumanchi: control of robots and spacecraft. MS Mechanical Engineering, Carnegie Mellon University, 2023 to 2025.")
PAGES = []
# pages whose line drawing appears only on the social card (tools/make_og.py holds it)
CARD_DRAWINGS = {"argus-mission"}

LIGHTBOX = '<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Image viewer" hidden><button type="button" aria-label="Close image" class="lb-close">&times;</button><div class="lb-box"><img alt=""></div><div class="lb-bar" hidden><button type="button" class="lb-size">Actual size</button><span class="lb-hint" hidden>Drag or scroll to see the rest</span></div></div>'
# Owner to supply, e.g. "Graduated May 2025; open to roles in ...". Renders nothing while empty.
STATUS = ""

import datetime
def _read(path):
    try:
        with open(path, encoding="utf-8") as f: return f.read()
    except FileNotFoundError:
        return ""
def _loc(n): return BASE if n == "index.html" else BASE + n
# the previous build is the record: git history is useless here in a shallow clone
OLD_DATES = dict(re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>", _read(os.path.join(OUT, "sitemap.xml"))))
DATES = {}
def fingerprint(doc):
    """What a search engine would call the page: main content and JSON-LD, ignoring cache-busting queries."""
    parts = re.findall(r'<script type="application/ld\+json">.*?</script>|<main id="main">.*?</main>', doc, re.S)
    return re.sub(r'\?v=\d+|, "dateModified": "[^"]*"', "", "".join(parts))
def lastmod(n):
    return f"<lastmod>{DATES[n]}</lastmod>"

# a figure and its unit, or the two years of a range, never part at a line end; text only, so tags, attributes, scripts and drawings are left alone
UNITS = r"m/s|km/h|km|cm|mm|mAh|m|s|gal|seconds|minutes|weeks?|orbits|steps|million|core|bit"
def bind_units(markup):
    parts = re.split(r"(<(?:script|style|svg)\b.*?</(?:script|style|svg)>|<[^>]*>)", markup, flags=re.S)
    parts[::2] = [re.sub(r"(\d%?M?)\s+(?=(?:" + UNITS + r")(?![\w/]))", "\\1\u00a0", t) for t in parts[::2]]
    parts[::2] = [re.sub(r"(?<!\d)((?:19|20)\d\d&ndash;(?:19|20)\d\d)(?!\d)", r'<span class="nw">\1</span>', t) for t in parts[::2]]
    return "".join(parts)

def page(fname, title, desc, body, active, ld=None, og=OG):
    PAGES.append(fname)
    URL = BASE if fname == "index.html" else BASE + fname
    ldtag = ("\n<script type=\"application/ld+json\">" + json.dumps(ld, ensure_ascii=False) + "</script>") if ld else ""
    nav = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{t}</a>'
        for k, h, t in [("home", "index.html", "Home"), ("about", "about.html", "About"), ("projects", "projects.html", "Projects")])
    full = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{'<meta name="robots" content="noindex">' + chr(10) if fname == "404.html" else ""}<meta name="color-scheme" content="light dark"><meta name="theme-color" content="#efe7d6" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#1f1a15" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{og[0]}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{html.escape(og[1])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{og[0]}">
<link rel="canonical" href="{URL}">
<link rel="icon" href="{FAVICON}">
<link rel="apple-touch-icon" href="assets/touch-icon.png">{ldtag}
{FONTS}{'<link rel="preconnect" href="https://static.wixstatic.com">' if 'static.wixstatic.com' in body else ""}
<script>document.documentElement.classList.add('js');try{{var t=localStorage.getItem('theme');if(t){{document.documentElement.setAttribute('data-theme',t);document.querySelectorAll('meta[name=theme-color]').forEach(function(m){{m.setAttribute('content',t==='dark'?'#1f1a15':'#efe7d6')}})}}}}catch(e){{}}</script>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <a class="brand" href="index.html"><span class="mark">K</span><span class="brand-name">Karthik Karumanchi</span></a>
  <nav aria-label="Main">{nav}</nav>
  <div class="header-tools">
    <a class="hdr-resume" href="{RESUME}">Resume (PDF)</a>
    <a class="icon-btn" href="{LINKEDIN}" aria-label="LinkedIn">{ICON_LI}</a>
    <a class="icon-btn" href="{GITHUB}" aria-label="GitHub">{ICON_GH}</a>
    <button class="icon-btn" id="theme" type="button" aria-label="Toggle light and dark theme"><span class="i-sun">{SUN}</span><span class="i-moon">{MOON}</span></button>
  </div>
</header>
<main id="main">
{bind_units(body)}
</main>
<footer class="site-footer">
  <div class="footer-inner">
    <p>To get in touch, message me on LinkedIn.</p>
    <div class="footer-links">
      <a class="addr" href="{LINKEDIN}">LinkedIn</a>
      <a class="addr" href="{GITHUB}">GitHub</a>
      <a href="{RESUME}">Resume (PDF)</a>
    </div>
  </div>
  <p class="copyright">&copy; Karthik Karumanchi.{" Set in DM Serif Display and Source Serif 4."}</p>
</footer>
{LIGHTBOX if 'class="zoom"' in body else ""}
<script src="assets/site.js"></script>
</body>
</html>
"""
    path = os.path.join(OUT, fname)
    same = fingerprint(_read(path)) == fingerprint(full)
    DATES[fname] = (same and OLD_DATES.get(_loc(fname))) or datetime.date.today().isoformat()
    with open(path, "w") as f:
        f.write(full.replace(MODIFIED, DATES[fname]))

def row_item(p, first=False, eager=False, feature=False):
    m = META[p["slug"]]
    n = PROJECTS.index(p) + 1
    stamp = f'<span class="stamp s-{p["slug"].split("-")[0]}">{m["stamp"]}</span>' if m.get("stamp") else ""
    if feature: t = feature_thumb(p)
    elif p["slug"] == START_HERE:  # the same drawing as Home, at thumbnail size: the page's definition diagram cannot be read at 96x72
        t = f'<span class="thumb mini"><svg viewBox="92 -2 298 204" aria-hidden="true">{PLATES[p["slug"]][0]}</svg></span>'
    else: t = f'<span class="thumb"><img {srcs(p["thumb"], "fill", 288, 216)} alt="" width="96" height="72"{"" if eager else " loading=\"lazy\""}></span>'
    return f"""<li data-tags="{' '.join(x.lower() for x in m['tags'])}"><a class="row{' plate-row' if feature else ' has-thumb'}{' start' if first else ''}" href="{p['slug']}.html" aria-labelledby="rt-{p['slug']}" aria-describedby="rd-{p['slug']}">{t}<span class="txt"><h3 id="rt-{p['slug']}">{soft(p['title'])}</h3><p>{html.escape(m.get('row', m['tldr']))}</p></span><span class="tags" id="rd-{p['slug']}"><b class="no" aria-hidden="true">{n:02d}</b>{'<span class="here">Start here</span>' if first else ''}{stamp}<span class="kinds">{' / '.join(m['tags'])}</span></span></a></li>"""

os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)

MODIFIED = "@modified@"  # page() swaps in the content date
PERSON = {"@context": "https://schema.org", "@type": "Person", "name": "Karthik Karumanchi", "url": BASE,
  "description": "Mechanical engineer working on control of robots and spacecraft.",
  "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Carnegie Mellon University"}, {"@type": "CollegeOrUniversity", "name": "Indian Institute of Technology Madras"}],
  "sameAs": [LINKEDIN, GITHUB]}

PROFILE_LD = {"@context": "https://schema.org", "@type": "ProfilePage", "url": BASE + "about.html", "dateModified": MODIFIED,
  "mainEntity": {**{k: v for k, v in PERSON.items() if k != "@context"}, "image": PROFILE}}

# ----------------------------------------------------------- home
home = f"""
<div class="home">
<div class="home-head">
  <h1>Karthik Karu&shy;manchi</h1>
  <p class="subhead">MS Mechanical Engineering<span class="phone-gpa">, GPA 4.0/4.0</span><span class="sub-sep">, </span><span class="sub-school">Carnegie Mellon University, 2023&ndash;2025</span></p>
</div>
<div class="intro-text">
  <p class="lede">I work on control of robots and spacecraft; the <a href="aerobraking-drl.html">Mars aerobraking project</a> is the one to start with. My research at CMU, in Prof. Howie Choset&rsquo;s Biorobotics Lab, was on compliant control of <a href="snake-robots.html">snake robots</a>. Before CMU I <a href="raftar-formula-racing.html">captained the Formula SAE team at IIT Madras</a>, which finished on the podium at Formula Bharat 2023.</p>
  <p class="lede">As a <a href="about.html#experience">Seagate intern</a> in 2024 I built a simulation tool that cut controller design iteration on a batch of 30 drives from <span class="hl"><span class="strike">three weeks</span> to 15 minutes.</span> Earlier: a CubeSat pin-puller at York University (2022) and a three-wheeler axle check at Tube Investments (2021).</p>
  <div class="actions">
    <a class="btn" href="{RESUME}">Resume (PDF)</a>
    <a class="textlink" href="{LINKEDIN}">LinkedIn</a>
  </div>
</div>
<section class="section">
  <div class="section-head"><h2>Projects</h2></div>
  <ul class="index">{"".join(row_item(p, first=(i == 0), feature=(i == 0)) for i, p in enumerate(PROJECTS))}</ul>
</section>
<!-- after the list in source; the grid places it beside the intro on desktop and above the list on tablet; hidden on phones unless STATUS is set -->
<aside class="ledger{' has-status' if STATUS else ''}" aria-label="Quick facts"><p class="ledger-h">For the record</p>
<dl>{f'<div><dt>Status</dt><dd>{STATUS}</dd></div>' if STATUS else ''}<div><dt>GPA</dt><dd><span class="gpa-cmu">4.0 / 4.0, CMU<br></span>9.3 / 10, IIT Madras</dd></div><div><dt>Toolbox</dt><dd>MPC, PPO, system ID, STM32, ANSYS</dd></div></dl></aside>
</div>
"""
page("index.html", "Karthik Karumanchi | Control of robots and spacecraft",
     "Karthik Karumanchi, MS Mechanical Engineering at Carnegie Mellon. Control of robots and spacecraft: aerobraking, quadrotor landing, snake robots.", home, "home", ld=PERSON)

# ----------------------------------------------------------- about
def tl(when, title, org, bullets=None, lines=None, id_=None):
    inner = ""
    if lines: inner += "".join(f"<p>{l}</p>" for l in lines)
    if bullets: inner += "<ul>" + "".join(f"<li>{b}</li>" for b in bullets) + "</ul>"
    return f"""<div class="tl-item"{f' id="{id_}"' if id_ else ''}><p class="when">{when}</p><h3>{title}</h3><p class="org">{org}</p>{inner}</div>"""

skills = [("Control and learning", ["Model predictive control", "Reinforcement learning (PPO)", "Adaptive &amp; compliant control", "B-dot attitude control", "Finite state machines"]),
          ("Analysis", ["System identification", "Orbit, power &amp; thermal analysis", "FEA (ANSYS)"]),
          ("Build and software", ["CAD (Autodesk Inventor)", "Embedded systems (STM32, SPI)", "TCP/IP tooling"])]
about = f"""
<section class="page-head"><h1>About {soft(SITE)}</h1></section>
<section class="section about">
  <div class="about-top">
    <div class="prose">
      <p>I did my Master&rsquo;s in Mechanical Engineering at Carnegie Mellon University (2023&ndash;2025), with a focus on robotics and adaptive control. In the Biorobotics Lab, under <a href="https://www.ri.cmu.edu/ri-faculty/howie-choset/">Prof. Howie Choset</a>, I implemented compliant, gait-based controllers on <a href="snake-robots.html">modular snake robots</a>.</p>
      <p>I earned my Bachelor&rsquo;s in Mechanical Engineering at the Indian Institute of Technology Madras. There I contributed to Raftar Formula Racing, modeling, designing and manufacturing the suspension and brakes for IIT Madras&rsquo;s first electric Formula SAE car, the RFR23. In my senior year, I captained the team to a <a href="raftar-formula-racing.html">podium finish</a> at Formula Bharat 2023.</p>
      <p class="contact"><a class="textlink" href="{RESUME}">Resume (PDF)</a> <a class="textlink" href="{LINKEDIN}">LinkedIn</a></p>
    </div>
    <img class="portrait" {srcs(PROFILE[len(M):], "fit", 840, 1260)} alt="Portrait of Karthik Karumanchi">
    <aside class="ledger toc" aria-label="On this page"><p class="ledger-h">On this page</p><dl><div><dt><a href="#experience">Experience</a></dt></div><div><dt><a href="#education">Education</a></dt></div><div><dt><a href="#skills">Skills &amp; tools</a></dt></div></dl></aside>
  </div>

  <h2 id="experience">Experience</h2>
  <div class="timeline">
    {tl("May &ndash; Aug 2024", "Advanced Control Engineer Intern", "Seagate Technology &middot; Shakopee, MN",
        bullets=["Built a tool that simulates HDD head tiering tests, so track-follow controllers can be tuned without the factory in the loop.",
                 "Designed a server-client architecture over JSON-formatted TCP/IP so the tool is accessible globally.",
                 "Cut controller design iteration time on a batch of 30 drives from <strong><span class='strike'>three weeks</span> to 15 minutes</strong>."], id_="seagate")}
    {tl("May &ndash; Aug 2022", "MITACS Globalink Research Intern", "York University &middot; Toronto, Canada",
        bullets=["Implemented a pin-puller mechanism to reliably provide the impulse that deploys a 3U CubeSat in LEO.",
                 "Found the CubeSat&rsquo;s power limits by computing the solar energy incident on it in orbit.",
                 "Defined the operating temperature range in orbit to guide the satellite&rsquo;s electronic design requirements."])}
    {tl("Jun &ndash; Jul 2021", "Mechanical Simulations Intern", "Tube Investments India Ltd. &middot; Chennai, India",
        bullets=["Evaluated the safety of an electric three-wheeler&rsquo;s rear axle under 3g impulse loading.",
                 "Predicted transmission fluid leakage from failure of specific gearbox flange bolts under that load.",
                 "Recommended larger bolts and higher pretension to reduce failure risk and improve safety."])}
  </div>

  <h2 id="education">Education</h2>
  <div class="timeline">
    {tl("2023&ndash;2025", "MS Mechanical Engineering", "Carnegie Mellon University &middot; Pittsburgh, PA",
        lines=["<strong>Research:</strong> Compliant control of snake robots, Biorobotics Lab", "<strong>Courses:</strong> Advanced Control Systems Integration, Intro to Robot Learning", "<strong>GPA:</strong> 4.0 / 4.0"])}
    {tl("2019&ndash;2023", "B.Tech Mechanical Engineering", "Indian Institute of Technology Madras &middot; Chennai, India",
        lines=["<strong>Courses:</strong> Optimal Control, Multibody Dynamics, System Identification", "<strong>Activities:</strong> Captain of Raftar Formula Racing, the Formula SAE team of IIT Madras", "<strong>GPA:</strong> 9.3 / 10"])}
  </div>

  <h2 id="skills">Skills &amp; tools</h2>
  <div class="skill-cols">{"".join(f'<div><h3 class="skill-group">{g}</h3><ul class="skills">' + "".join(f'<li>{x}</li>' for x in items) + '</ul></div>' for g, items in skills)}</div>
</section>
"""
page("about.html", "About Karthik Karumanchi: mechanical engineering, CMU and IIT Madras", "Education and professional experience of Karthik Karumanchi: CMU, IIT Madras, Seagate, York University and Tube Investments.", about, "about", ld=PROFILE_LD)

# ----------------------------------------------------------- projects index
filters = '<button class="filter active" data-filter="all" type="button" aria-pressed="true">All</button>' + "".join(
    f'<button class="filter" data-filter="{t.lower()}" type="button" aria-pressed="false">{t}</button>' for t in FILTERS)
projects = f"""
<section class="page-head">
  <h1>Projects</h1>
  <div class="filters" role="group" aria-label="Filter projects">{filters}</div>
  <p class="sr-only" id="filter-status" role="status" aria-live="polite"></p>
</section>
<section class="section">
  <h2 class="sr-only">All projects</h2>
  <ul class="index" id="project-list">{"".join(row_item(p, first=(i == 0), eager=(i == 0)) for i, p in enumerate(PROJECTS))}</ul>
  <p class="empty" id="empty" hidden>No projects match that filter.</p>
</section>
"""
page("projects.html", "Robotics, controls and space projects | Karthik Karumanchi", "Nine projects: aerobraking, quadrotor landing, snake robots, tethered nanosatellites, a Formula SAE car, a mini submarine and more.", projects, "projects", ld={"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": q["title"], "url": BASE + q["slug"] + ".html"} for i, q in enumerate(PROJECTS)]})

# ----------------------------------------------------------- project pages
def first_fact(slug):
    if "teaser" in META[slug]: return META[slug]["teaser"]
    k, v = META[slug]['results'][0]
    return f'{k}: {v}'
def facts(pairs):
    """Neighbouring short facts are marked so phones can set them two across."""
    short = [len(v) <= 15 for _, v in pairs]
    cls = [["stamped"] if k == "Time allowed" else [] for k, _ in pairs]
    j = 0
    while j < len(pairs) - 1:
        if short[j] and short[j + 1]:
            for n in (j, j + 1):
                cls[n].append("half")
                if j + 2 == len(pairs): cls[n].append("end")
            j += 2
        else: j += 1
    return "".join((f'<div class="{" ".join(c)}">' if c else "<div>") + f"<dt>{k}</dt><dd>{v}</dd></div>" for c, (k, v) in zip(cls, pairs))

for i, p in enumerate(PROJECTS):
    m = META[p["slug"]]
    res = facts(m["results"])
    pager_prev = pager_next = ""
    if i > 0:
        q = PROJECTS[i - 1]
        pager_prev = f'<a href="{q["slug"]}.html"><span>&larr; Previous</span><strong>{soft(q["title"])}</strong><em>{html.escape(first_fact(q["slug"]))}</em></a>'
    if i < len(PROJECTS) - 1:
        q = PROJECTS[i + 1]
        pager_next = f'<a href="{q["slug"]}.html" class="next"><span>Next &rarr;</span><strong>{soft(q["title"])}</strong><em>{html.escape(first_fact(q["slug"]))}</em></a>'
    else:  # last page: the empty slot leads back to the index
        pager_next = '<a href="projects.html" class="next"><span>&larr; Back to the index</span><strong>All projects</strong></a>'
    lead = p["lead"].strip().replace(' loading="lazy"', "").replace(' decoding="async"', ' fetchpriority="high" decoding="async"', 1)
    assert ("<!--plate-->" in p["body"]) == (p["slug"] in PLATES and p["slug"] != START_HERE), p["slug"]
    rest = p["body"].replace("<!--plate-->", plate(p["slug"]) if p["slug"] in PLATES else "").replace("<!--result-plate-->", plate("aerobraking-result")).replace("<!--pair-plate-->", plate("tether-pair"))
    if not lead:  # no lead picture: the first figure can land in the first screen, so load it eagerly
        rest = rest.replace(' loading="lazy"', "", 1)
    body = f"""
<section class="proj-hero">
  <nav class="crumbs" aria-label="Breadcrumb"><a class="by" href="index.html">{SITE}</a><span class="sep" aria-hidden="true">/</span><a class="crumb" href="projects.html"><span class="back" aria-hidden="true">&larr; </span>All projects</a></nav>
  <p class="tags">{' / '.join(m['tags'])}</p>
  <h1>{soft(p['title'])}</h1>
  <p class="tldr">{html.escape(m['tldr'])}</p>
</section>
<section class="section narrow" style="padding-top:0">
  {f'<p class="facts-h">{m["facts_head"]}</p>' if "facts_head" in m else ""}
  {f'<dl class="facts">{res}</dl>' if res else ""}
  <article class="prose project">
  {lead}
  {rest}
  </article>
  <nav class="pager" aria-label="More projects">
    {pager_prev}
    {pager_next}
  </nav>
</section>
"""
    card = f'{BASE}assets/og-{p["slug"]}.png?v={OG_V}'
    art = "with a line drawing, not to scale" if 'class="plate ' in body or p["slug"] in CARD_DRAWINGS else "title card"
    page(p["slug"] + ".html", f"{p.get('doc_title', p['title'])} | {SITE}", p["desc"], body, "projects",
         og=(card, f"{p['title']}, a project by {SITE} ({art})"),
         ld={"@context": "https://schema.org", "@graph": [
             {"@type": "CreativeWork", "name": p["title"], "description": p["desc"],
              # team work (Raftar) and work the page does not call solo are contributions
              "url": BASE + p["slug"] + ".html", "contributor" if p["slug"] in TEAM_OR_UNSTATED else "author": {"@type": "Person", "name": "Karthik Karumanchi", "url": BASE}},
             {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": n + 1, "name": t, "item": u} for n, (t, u) in
              enumerate([("Home", BASE), ("Projects", BASE + "projects.html"), (p["title"], BASE + p["slug"] + ".html")])]}]})

page("404.html", "Page not found | Karthik Karumanchi", "This page does not exist. Go back home or see the projects.",
     '<section class="page-head"><h1>That page doesn&rsquo;t exist.</h1><p class="lede" style="margin-top:16px">This page failed to <a href="hasselhoff-submarine.html">land on the target</a>.</p><p class="actions"><a class="btn" href="index.html">Back home</a> <a class="textlink" href="projects.html">See the projects</a></p></section>', "")

with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE if n == 'index.html' else BASE + n}</loc>{lastmod(n)}</url>\n" for n in PAGES if n != "404.html") + "</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")

# ----------------------------------------------------------- css
# the one dark palette: written into both the toggled theme and the system-setting query, so they cannot drift
DARK = "--bg:#1f1a15; --bg2:#272019; --fg:#eadfc8; --muted:#d9cfba; --ink:#9a8c71; --line:#4f4436; --card:#2a231b; --a1:#e8a652; --a2:#7fc4b0; --hi:#d9a441; --btn-bg:#e8a652; --btn-fg:#1d1814; --shadowc:#0c0a08; --grid:#2d251c; --band-bg:#14100c; --band-fg:#eadfc8; --band-mute:#b8ab95; --band-link:#e8a652;"
css = r"""
:root{
  color-scheme:light dark;
  --bg:#efe7d6; --bg2:#e5dbc3; --fg:#2b2118; --muted:#5b4e40; --ink:#2b2118; --line:#b9ab8a; --card:#f7f1e3;
  --a1:#9c3a22; --a2:#2f6f62; --hi:#d9a441; --btn-bg:#b4452b; --btn-fg:#f7f1e3; --shadowc:#2b2118;
  --maxw:1040px; --grid:#e3d9c1; --band-bg:#2b2118; --band-fg:#efe7d6; --band-mute:#c9bca2; --band-link:#e8a652;
  --serif:"DM Serif Display","DM Serif fallback",Georgia,"Times New Roman",serif;
  --text:"Source Serif 4","Source Serif fallback",Georgia,"Times New Roman",serif;
  --sans:"Source Serif 4","Source Serif fallback",Georgia,"Times New Roman",serif; /* UI chrome uses the print text face, not a system sans */
  --mono:ui-monospace,Menlo,Consolas,monospace;
  --grain:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .17 0 0 0 0 .13 0 0 0 0 .09 0 0 0 .16 0'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E");
}
/* dark = inverted print: dark paper, tan ink rules, hard shadows go darker than the paper */
:root[data-theme="light"]{color-scheme:light}
:root[data-theme="dark"]{
  color-scheme:dark;
  /*DARK*/
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    /*DARK*/
  }
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:80px}
body{margin:0;background:var(--bg) var(--grain);color:var(--fg);font:1.125rem/1.6 var(--text);-webkit-font-smoothing:antialiased;overflow-x:clip;min-height:100vh;min-height:100dvh;display:flex;flex-direction:column}
main{flex:1 0 auto}
img{max-width:100%;height:auto;display:block}
a{color:var(--a1);text-underline-offset:3px;text-decoration-thickness:1px}
h1,h2,h3{font-family:var(--serif);font-weight:400;line-height:1.1;letter-spacing:-.005em;margin:0 0 .5em;overflow-wrap:break-word;hyphens:none}
.pager strong{hyphens:none}
h1{font-size:clamp(2.3rem,6vw,3.8rem)}
h2{font-size:clamp(1.6rem,3vw,2.1rem);margin-top:2em}
h3{font-size:1.3rem}
.muted{color:var(--muted)}
.skip{position:absolute;left:-999px;top:8px;background:var(--fg);color:var(--bg);padding:8px 14px;z-index:100}
.skip:focus{left:8px}
:focus-visible{outline:3px solid var(--a1);outline-offset:3px}

/* header: double rule underneath, like a printed masthead */
.site-header{position:sticky;top:0;z-index:50;display:flex;flex-wrap:wrap;align-items:center;gap:20px;padding:6px max(20px,calc((100% - var(--maxw))/2 + 20px));background:var(--bg);border-bottom:5px double var(--ink);font-family:var(--sans)}
.brand{display:flex;align-items:center;gap:10px;color:var(--fg);text-decoration:none;font-family:var(--serif);font-size:1.25rem;margin-right:auto;min-height:44px;min-width:44px;justify-content:center}
.mark{display:grid;place-items:center;width:34px;height:34px;border:2px solid var(--ink);background:var(--hi);color:#2b2118;font-family:var(--serif);font-size:21px;line-height:1}
.site-header nav{display:flex;flex-wrap:wrap;gap:4px}
.site-header nav a{color:var(--fg);text-decoration:none;font-weight:500;font-size:.95rem;padding:0 12px;min-height:44px;display:inline-flex;align-items:center;border-bottom:3px solid transparent}
.site-header nav a:hover{border-color:var(--line)}
.site-header nav a[aria-current]{border-color:var(--a1)}
.header-tools{display:flex;flex-wrap:wrap;gap:2px;align-items:center}
.hdr-resume{color:var(--fg);font:500 .95rem var(--sans);padding:0 12px;min-height:44px;display:inline-flex;align-items:center;text-decoration:none;border-bottom:3px solid transparent}
.hdr-resume:hover{border-color:var(--line)}
.icon-btn{display:grid;place-items:center;flex:none;width:44px;height:44px;border:0;background:transparent;color:var(--fg);cursor:pointer}
.icon-btn:hover{color:var(--a1)}
.icon-btn svg{width:20px;height:20px}
#theme{display:none}
.js #theme{display:grid}
#theme .i-moon{display:none}
:root[data-theme="dark"] #theme .i-sun{display:none}
:root[data-theme="dark"] #theme .i-moon{display:inline}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]) #theme .i-sun{display:none}
  :root:not([data-theme="light"]) #theme .i-moon{display:inline}
}

/* the only boxed, shadowed things: the primary button and filter buttons */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:12px 22px;min-height:46px;background:var(--btn-bg);color:var(--btn-fg);text-decoration:none;font:600 .95rem var(--sans);border:2px solid var(--ink);box-shadow:4px 4px 0 var(--shadowc);transition:transform .12s,box-shadow .12s}
.btn:hover{transform:translate(-2px,-2px);box-shadow:6px 6px 0 var(--shadowc)}
.btn:active{transform:translate(1px,1px);box-shadow:1px 1px 0 var(--shadowc)}
.btn.small{padding:9px 18px;min-height:44px;font-size:.9rem}
.btn svg{width:18px;height:18px}
.textlink{display:inline-flex;align-items:center;min-height:44px;color:var(--a1);font:500 .98rem var(--sans);padding:0 4px}
.tags{font-family:var(--mono);font-size:.82rem;color:var(--muted);letter-spacing:.02em}
.more-link{display:inline-flex;align-items:center;min-height:44px;color:var(--a1);font:500 .95rem var(--sans)}
.more-link:hover{background:var(--hi);color:#2b2118;text-decoration:none}
.hl{background:var(--hi);color:#2b2118;padding:0 3px}
/* one unbroken marker band, unless large reader text needs the line back (em follows the font setting) */
@media (min-width:19em){.hl{white-space:nowrap}}
.skill-group{font:600 .8rem var(--mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:1.4em 0 .4em}
.skills{margin:0;padding:0;list-style:none;font-size:1rem}
.skills li{padding:5px 0;border-bottom:1px solid var(--line);break-inside:avoid}

/* intro (home) */
.home{max-width:var(--maxw);margin:0 auto;padding:56px 20px 0;display:grid;grid-template-columns:minmax(0,1fr) 240px;column-gap:56px;align-items:start}
.home-head{grid-column:1/-1}
.home h1{margin-bottom:.15em}
.intro-text{grid-column:1;grid-row:2;padding-bottom:8px}
.home>.ledger{grid-column:2;grid-row:2}
.home>.section{grid-column:1/-1;grid-row:3;width:100%;padding-left:0;padding-right:0}
.nw{white-space:nowrap}
.subhead{font-family:var(--mono);font-size:.9rem;color:var(--muted);margin:0 0 26px}
/* on phones the CMU GPA sits up in the line under the name,
   which breaks into degree and GPA, then school and years */
.phone-gpa{display:none}
@media screen and (max-width:620px){.phone-gpa{display:inline}.sub-sep,.gpa-cmu{display:none}.sub-school{display:block}}
.lede{font-size:1.2rem;max-width:34em;margin:0 0 1em}
.actions{display:flex;flex-wrap:wrap;align-items:center;gap:6px 22px;margin-top:26px}

.strike{text-decoration:line-through;text-decoration-thickness:2px}
.ledger{border-top:3px solid var(--ink);padding-top:8px;font-family:var(--mono);font-size:.85rem}
.ledger .ledger-h{margin:0 0 4px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em;font-size:.75rem}
.ledger dl{margin:0}
.ledger dl div{padding:9px 0;border-bottom:1px solid var(--line)}
.ledger dt{color:var(--muted);font-size:.78rem}
.ledger dd{margin:1px 0 0;color:var(--fg);line-height:1.35}
.mono-block{font-family:var(--mono);font-size:.85rem;line-height:1.5;border:1px solid var(--ink);background:var(--bg2,transparent);padding:10px 12px;overflow-wrap:anywhere}.mono-block span{color:var(--muted)}
.row .no{display:block;color:var(--fg);font-weight:700;font-size:.85rem;margin-bottom:2px}

/* sections */
.section{max-width:var(--maxw);margin:0 auto;padding:44px 20px}
.section.narrow{max-width:760px}
.section-head{display:flex;align-items:baseline;justify-content:space-between;gap:16px;margin-bottom:6px;border-bottom:3px solid var(--ink);padding-bottom:6px}
.section-head h2{margin:0}
.page-head{padding:48px 20px 12px;max-width:var(--maxw);margin:0 auto}
.page-head.narrow{max-width:760px}
.page-head h1{max-width:26ch;margin-bottom:0}
.page-head:has(.filters)+.section{padding-top:20px}
.filters{display:none;flex-wrap:wrap;gap:8px;margin-top:24px}
.js .filters{display:flex}
.filter{border:2px solid var(--ink);background:var(--card);color:var(--fg);padding:0 14px;min-height:44px;font:500 .9rem var(--sans);cursor:pointer}
.filter:hover{background:var(--hi);color:#2b2118}
.filter.active{background:var(--fg);color:var(--bg)}
.empty{color:var(--muted);padding:24px 0}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}

/* project index: ruled rows, like a table of contents */
.index{list-style:none;margin:0;padding:0}
.index li[hidden]{display:none}
.row{display:grid;grid-template-columns:minmax(0,1fr) 240px;gap:8px 24px;align-items:baseline;padding:18px 8px;margin:0 -8px;border-bottom:1px solid var(--line);color:inherit;text-decoration:none;min-height:44px}
.row.has-thumb{grid-template-columns:96px minmax(0,1fr) 240px;align-items:start}
.row.has-thumb .thumb{margin-top:4px}
.row.no-thumb{grid-template-columns:1fr 240px;align-items:baseline}
.row.no-thumb .thumb{display:none}
.row .thumb{width:96px;height:72px;border:1px solid var(--ink);background:var(--bg2);overflow:hidden}
.row .thumb img{width:100%;height:100%;object-fit:cover;filter:saturate(.85) sepia(.15)}
.row h3{margin:0 0 .15em;font-size:1.35rem}
.row p{margin:0;color:var(--fg);font-size:1rem;line-height:1.45;max-width:46em}
.row:hover{background:var(--card);box-shadow:inset 4px 0 0 var(--a1)}
.row:active{transform:translate(2px,2px)}
.row.start h3{font-size:1.65rem}
.row.plate-row{grid-template-columns:220px minmax(0,1fr) 240px;align-items:start;padding-top:22px;padding-bottom:22px}
.row .thumb.plate-thumb{display:block;width:220px;height:auto;margin-top:4px;background-color:var(--card);background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:16px 16px}
.plate-thumb svg{display:block;width:100%;height:auto;padding:8px 10px;fill:none;stroke:var(--fg);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.plate-thumb svg *{vector-effect:non-scaling-stroke}
.plate-thumb svg{max-height:176px}
.row .thumb.mini{background:var(--card)}
.thumb.mini svg{display:block;width:100%;height:100%;padding:3px;fill:none;stroke:var(--fg);stroke-width:1.3;stroke-linejoin:round}
.thumb.mini svg *{vector-effect:non-scaling-stroke}
.thumb.mini .paper{fill:var(--card)}.thumb.mini .acc{stroke:var(--a1)}.thumb.mini .dash{stroke-dasharray:3 3;stroke-width:1}
.plate-thumb text{display:none}
.plate-thumb::after{content:attr(data-cap);display:block;padding:5px 8px;border-top:1px solid var(--ink);background:var(--bg);font:500 .75rem var(--mono);letter-spacing:.04em;color:var(--fg)}
.plate-thumb .paper{fill:var(--card)}.plate-thumb .thick{stroke-width:3}.plate-thumb .acc{stroke:var(--a1)}.plate-thumb .fill{fill:var(--fg)}.plate-thumb .dash{stroke-dasharray:4 4;stroke-width:1.5}
.header-tools{margin-left:6px;padding-left:10px;border-left:1px solid var(--line)}
.tags .here{display:block;margin:0 0 8px;padding:0 0 2px;font:700 .8rem var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--fg);border-bottom:3px solid var(--a1);width:max-content;max-width:100%}
.facts div.stamped dd{cursor:pointer;user-select:none;-webkit-user-select:none;touch-action:manipulation}
.filter:active{transform:translate(2px,2px)}
@media (max-width:480px){.filters{gap:6px}.filter{flex:1 1 auto;min-width:44px;padding:0 6px;font-size:.85rem}}
.row:hover h3{text-decoration:underline;text-decoration-thickness:1px}

/* figure plates: drawn from facts on the page, graph-paper ground like a lab notebook */
.project figure.plate{margin:0 0 1.8em;border:1px solid var(--ink);background-color:var(--card);background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:20px 20px}
.plate svg{display:block;width:100%;height:auto;fill:none;stroke:var(--fg);stroke-width:2;stroke-linecap:round;stroke-linejoin:round;font:600 13px var(--mono)}
.plate text{fill:var(--fg);stroke:none}
.plate .paper{fill:var(--card)}
.plate .thick{stroke-width:5}
.plate .dash{stroke-dasharray:6 6;stroke-width:1.5}
.plate .acc{stroke:var(--a1)}
.plate .fill{fill:var(--fg)}
.plate figcaption{margin:0;padding:8px 12px;background:var(--bg);border-top:1px solid var(--ink)}
.plate figcaption{display:flex;flex-wrap:wrap;gap:2px 12px;align-items:baseline}
.plate figcaption b{font:700 .78rem var(--mono);letter-spacing:.06em;text-transform:uppercase;margin-right:8px}
@media (max-width:620px){.plate svg{font-size:18px}}
/* wide screens: keep drawing labels no larger than body text */
.plate svg{max-width:600px;margin:0 auto}

/* about */
/* section rules run the full width like Home's at every size; running text keeps its measure */
.about .tl-item>*{max-width:38em}
/* wide screens: each date has its own column just left of its title */
@media screen and (min-width:861px){
  .about .tl-item{display:grid;grid-template-columns:7.5rem minmax(0,38em);column-gap:28px;align-items:baseline}
  .about .tl-item>*{grid-column:2}
  .about .tl-item>.when{grid-column:1;grid-row:1}
}
.section.about>h2{border-top:1px solid var(--line);padding-top:.6em;position:relative}
.about-top{display:grid;grid-template-columns:minmax(0,38em) 280px;gap:24px 56px;align-items:start}
.about-top.no-portrait .portrait{display:none}
.about-top .toc{display:none}
.about-top .prose p:last-child{margin-bottom:0}
.about-top .prose .contact{display:flex;flex-wrap:wrap;gap:0 22px}
.about-top .contact .textlink{padding-left:0}
.about-top.no-portrait{grid-template-columns:minmax(0,38em) 280px}
.about-top.no-portrait .toc{display:block}
.toc dt a{display:flex;align-items:center;min-height:44px;color:var(--fg);text-decoration:none;font-size:.9rem}
.toc dt a:hover{color:var(--a1);text-decoration:underline}
.about-top .portrait{width:100%;height:auto;aspect-ratio:auto 2/3;max-width:280px;margin-top:.4em;border:1px solid var(--ink)}
.skill-cols{margin-top:6px;border-top:3px solid var(--ink);display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 40px}
.skill-cols .skill-group{margin-top:1em}
.stamp{display:inline-block;margin:0 0 6px;padding:2px 6px;border:2px solid var(--a1);color:var(--a1);font:700 .75rem var(--mono);letter-spacing:.06em;text-transform:uppercase;transform:rotate(-1.5deg)}
.stamp.s-raftar{transform:none}
.stamp .unit{text-transform:none} /* capitals would turn m/s into M/S */
.tags .stamp{display:block;width:fit-content;max-width:100%}
.facts div.stamped dd button{font:inherit;color:inherit;letter-spacing:inherit;text-transform:inherit;background:none;border:0;padding:0;min-height:44px;cursor:pointer;touch-action:manipulation;-webkit-user-select:none;user-select:none}
.facts div.stamped dd{display:inline-block;border:2px solid var(--a1);color:var(--a1);padding:0 8px;transform:rotate(-1.5deg);font-family:var(--mono);font-size:1rem;text-transform:uppercase;letter-spacing:.04em;font-weight:700}
.broken-fig a.zoom,.broken-fig img{display:none}
.project figure a.open-img{display:flex;align-items:center;width:fit-content;max-width:100%;min-height:44px;padding:0 10px;border:2px solid var(--ink);color:var(--fg);font:400 .8rem/1.4 var(--mono);letter-spacing:.02em;text-decoration:none;box-shadow:2px 2px 0 var(--ink)}
.project figure a.open-img:hover{background:var(--fg);color:var(--bg)}
.project figure a.open-img img{display:none}
.project figure.broken-fig{display:none}
.prose p{margin:0 0 1.1em}
/* running text stays under about 80 characters a line; figures and rules keep the full column */
.project>p:not(.mono-block),.project>ol,.project>ul,.project>figure:not(.plate)>figcaption,.about .prose p{max-width:57ch}
.timeline{margin-top:6px}
.tl-item{padding:16px 0 12px;border-top:1px solid var(--line)}
.tl-item:first-child{border-top:3px solid var(--ink)}
.tl-item .when{margin:0 0 2px;color:var(--a1);font-family:var(--mono);font-size:.82rem;font-weight:500}
.tl-item h3{margin:0}
.tl-item .org{margin:2px 0 8px;color:var(--muted)}
.tl-item p{margin:.25em 0}
.tl-item ul{margin:.4em 0 0;padding-left:1.2em}
.tl-item li{margin:.4em 0}

/* aerobraking action set: notches on a ruled line, zero boxed in the middle; stacks on phones */
.notches{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:end;gap:0 10px;margin:1.2em 0 1.6em;padding:10px 0 12px;border-top:3px solid var(--ink);border-bottom:1px solid var(--ink);font:500 .8rem var(--mono)}
.notches p{margin:0 0 8px;color:var(--muted)}
.notches>div:last-child p{text-align:right}
.project .notches ul{display:flex;flex-wrap:wrap;row-gap:8px;list-style:none;margin:0;padding:0}
.notches li{flex:1 0 3.2em;text-align:center;border-bottom:2px solid var(--ink);padding-bottom:4px;position:relative;white-space:nowrap}
.notches li::after{content:"";position:absolute;left:50%;bottom:-2px;height:7px;border-left:2px solid var(--ink);transform:translate(-1px,100%)}
.notches .zero{text-align:center;border:2px solid var(--a1);color:var(--a1);padding:2px 8px;font-weight:700;text-transform:uppercase;letter-spacing:.04em}
.notches .zero b{display:block;font-size:1.3rem}
@media (max-width:779px){.notches{grid-template-columns:minmax(0,1fr);gap:14px}.notches>div:last-child p{text-align:left}.notches .zero{justify-self:center}.notches .zero b{display:inline;margin-right:6px}}
@media screen and (min-width:780px){.section.narrow .project>.notches{width:max(100%,720px);margin-left:min(0px,calc(50% - 360px))}}

/* project page: running head, then plain facts */
.proj-hero{max-width:760px;margin:0 auto;padding:28px 20px 8px}
.crumb{display:inline-flex;align-items:center;min-height:44px;margin-bottom:6px;color:var(--fg);font:500 1.05rem var(--sans);text-underline-offset:4px}
.crumb:hover{color:var(--a1)}
.crumb .back{margin-right:.35em}
/* phones drop the name from the masthead, so the running head of a project page carries it */
.crumbs{display:flex;flex-wrap:wrap;align-items:center;column-gap:10px}
.crumbs a{margin-bottom:6px}
.crumbs .by,.crumbs .sep{display:none}
.crumbs .by{align-items:center;min-height:44px;color:var(--fg);font:400 1.1rem var(--serif);text-underline-offset:4px}
.crumbs .sep{margin-bottom:6px;color:var(--muted)}
.proj-hero .tags{margin:0 0 10px}
.tldr{font-family:var(--text);font-size:1.3rem;line-height:1.45;margin:.2em 0 .9em;max-width:30em}
.section.narrow>.prose.project:first-child{margin-top:22px}
.facts-h{margin:22px 0 4px;color:var(--muted);font:500 .75rem var(--mono);text-transform:uppercase;letter-spacing:.08em}
.facts-h+.facts{margin-top:0}
.facts{display:flex;flex-wrap:wrap;margin:22px 0 28px;padding:0;border-top:3px solid var(--ink);border-bottom:1px solid var(--ink)}
.facts div{flex:0 1 auto;min-width:160px;padding:10px 44px 10px 0}
.facts dt{color:var(--muted);font:500 .8rem var(--mono)}
.facts dd{margin:2px 0 0;font-family:var(--serif);font-size:1.2rem;line-height:1.2}
.project h2{margin-top:1.8em;padding-top:.3em;border-top:1px solid var(--line)}
.project figure{margin:1.8em 0}
.project>:first-child,.project>.fig-row:first-child figure{margin-top:0}
.project h3{margin:1.6em 0 .4em;font-size:1.25em}
.project>.fig-row:first-child+p:not(.cap){margin-top:1.6em}
.result-line{font-size:1.25rem;line-height:1.45;border-left:4px solid var(--a1);padding-left:14px}
.prose p.result-line{margin-top:.6em}
.hold-hint{display:block;max-width:28ch;margin-top:6px;color:var(--muted);font:500 .8rem var(--mono)}
.project figure img{margin:0 auto;border:1px solid var(--ink)}
.project figure a.zoom{display:block;min-height:44px;cursor:zoom-in}
.project figure a.zoom.wait{min-height:220px;background:var(--card);border:1px solid var(--ink)}
.project figure.plain img{background:#fff;padding:8px}
.project figure canvas.still{display:block;max-width:100%;height:auto;margin:0 auto;border:1px solid var(--ink)}
.gif-toggle{display:block;align-self:flex-start;margin-top:auto;min-width:88px;min-height:44px;padding:0 16px;border:2px solid var(--ink);background:var(--card);color:var(--fg);font:600 .9rem var(--sans);cursor:pointer}
.gif-toggle:hover{background:var(--hi);color:#2b2118}
.project figure.narrow img{max-width:min(320px,100%)}
.project figure.tall img{max-height:520px;width:auto}
/* a captioned picture sits flush left, so picture and caption share one edge however small it is */
.project figure:not(.plate):has(>figcaption) :is(img,canvas.still){margin-left:0}
.project figure.narrow>figcaption{max-width:min(320px,100%)}
figcaption,.cap{color:var(--muted);font-size:.92rem;text-align:left;margin-top:.7em;line-height:1.5}
.fig-row{display:flex;flex-wrap:wrap;gap:20px;align-items:flex-start;justify-content:center;margin:1.8em 0}
.fig-row figure{flex:1 1 220px;margin:0}
/* a shared caption is the row's last line: its left edge, tight under the figures */
.fig-row>.cap{flex:0 0 100%;margin:-12px auto 0 0}
.fig-row:has(.gif-toggle){row-gap:32px;align-items:stretch}
.fig-row figure:has(.gif-toggle){display:flex;flex-direction:column}
.fig-row figure:has(.gif-toggle) figcaption{margin-bottom:8px}
.project ol,.project ul{padding-left:1.3em}
/* a round, set like the rules on the inside of a game box: ruled lines, each step named in the margin */
.project ol.round{max-width:none;list-style:none;counter-reset:step;margin:1.2em 0 1.8em;padding:0;border-top:3px solid var(--ink);border-bottom:3px solid var(--ink)}
.round li{counter-increment:step;display:grid;grid-template-columns:8.5em minmax(0,1fr);gap:2px 16px;padding:10px 0;border-top:1px solid var(--line)}
.round li:first-child{border-top:0}
.round b{font:700 .78rem/2 var(--mono);letter-spacing:.06em;text-transform:uppercase}
.round b::before{content:counter(step) ". "}
@media (max-width:620px){.round li{grid-template-columns:minmax(0,1fr)}}
/* ruled ledgers: sysid's coefficients and the submarine's parts, name in the margin */
.project dl.ruled{margin:1.2em 0 1.8em;border-top:3px solid var(--ink);border-bottom:3px solid var(--ink)}
.ruled div{display:grid;grid-template-columns:4.5em minmax(0,1fr);gap:2px 12px;padding:10px 0;border-top:1px solid var(--line)}
.ruled div:first-child{border-top:0}
.ruled dt{font-family:var(--serif);font-size:1.2em;line-height:1.35}
.ruled dd{margin:0;max-width:46ch}
.parts div{grid-template-columns:8.5em minmax(0,1fr);gap:2px 16px}
.parts dt{font:700 .78rem/2 var(--mono);letter-spacing:.06em;text-transform:uppercase}
@media (max-width:620px){.parts div{grid-template-columns:minmax(0,1fr)}}
@media (max-width:19em){.ruled div{grid-template-columns:minmax(0,1fr)}}
.project ol.ends li{margin:.35em 0}
.pager{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:56px;border-top:3px double var(--ink);padding-top:8px}
.pager a{display:block;padding:12px 8px;text-decoration:none;color:var(--fg);min-height:44px}
.pager a:hover{background:var(--card);box-shadow:inset 0 -3px 0 var(--a1)}
.pager span{display:block;color:var(--a1);font:500 .85rem var(--sans);margin-bottom:2px}
.pager strong{display:block;font-family:var(--serif);font-weight:400;font-size:1.15rem;line-height:1.25}
.pager em{display:block;margin-top:4px;color:var(--muted);font-size:.9rem;line-height:1.4;font-style:normal}
.pager .next{text-align:right}
.pager a:only-child{grid-column:1/-1}

/* project pages on wide screens: one centred text column set a size up; figures and the pager break out evenly either side */
@media screen and (min-width:780px){
  .section.narrow .facts div{padding-right:28px}
  /* three facts share one row: long labels take two lines and the values line up along the foot */
  .section.narrow .facts:has(>div:nth-child(3))>div{display:flex;flex-direction:column;justify-content:space-between}
  .section.narrow .facts:has(>div:nth-child(3)) dt{max-width:20ch}
  .proj-hero,.section.narrow{font-size:1.25rem;max-width:calc(57ch + 40px)}
  .proj-hero h1{font-size:3.1rem}
  .section.narrow .project>figure,.section.narrow .project>.fig-row,.section.narrow .pager{width:max(100%,720px);margin-left:min(0px,calc(50% - 360px))}
  .section.narrow .project>figure:not(.plate):not(.narrow)>figcaption{max-width:77ch}
  /* small and portrait pictures need no break-out: flush with the text */
  .section.narrow .project>figure:is(.narrow,.tall){width:auto;margin-left:0}
  /* a failed equation becomes a text link: back into the text column */
  .section.narrow .project>.fig-row:has(a.open-img),.section.narrow .project>figure.plain:has(a.open-img){width:auto;margin-left:0;flex-direction:column;align-items:flex-start;gap:0}
  .section.narrow .project>.fig-row:has(a.open-img){gap:20px}
  .project .fig-row:has(a.open-img)>figure{flex:none}
}

/* footer */
.site-footer{margin-top:40px;border-top:5px double var(--ink);background:var(--band-bg);color:var(--band-fg);padding:28px 0 24px;font-family:var(--sans)}
.footer-inner{max-width:var(--maxw);margin:0 auto;padding:0 20px;display:flex;flex-wrap:wrap;gap:8px 24px;align-items:center;justify-content:space-between}
.footer-inner p{margin:0}
.footer-links{display:flex;flex-wrap:wrap;gap:4px 18px}
.footer-links a{display:inline-flex;align-items:center;min-height:44px;color:var(--band-link);font-weight:500}
.site-footer :focus-visible{outline-color:var(--band-link)}
.copyright{max-width:var(--maxw);margin:10px auto 0;padding:0 20px;color:var(--band-mute);font-family:var(--mono);font-size:.78rem}

/* lightbox */
.lightbox{position:fixed;inset:0;z-index:200;background:rgba(20,16,12,.94);display:grid;grid-template:minmax(0,1fr)/minmax(0,1fr);place-items:center;padding:60px 8px;cursor:zoom-out}
.lightbox[hidden]{display:none}
.lb-box{display:grid;grid-template:minmax(0,1fr)/minmax(0,1fr);place-items:center;width:100%;height:100%;min-width:0;min-height:0}
.lightbox img{max-height:100%;max-width:100%;background:#fff;border:2px solid #efe7d6}
/* equations and tables: black ink that may be transparent, so always on white. Opens fitted so the whole image shows;
   "Actual size" turns the same white sheet into a box that pans */
.lightbox.plain:not([hidden]){display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:60px 8px 12px;cursor:default}
.lightbox.plain .lb-box{display:block;place-items:normal;flex:0 1 auto;width:fit-content;height:auto;max-width:100%;overflow:auto;overscroll-behavior:contain;background:#fff}
.lightbox.plain img{display:block;border:0;padding:12px;width:auto;height:auto;max-width:min(1200px,calc(100vw - 16px));max-height:calc(100vh - 136px);max-height:calc(100dvh - 136px)}
.lightbox.plain.zoomable img{cursor:zoom-in}
.lightbox.plain.actual img{max-width:1200px;max-height:none;cursor:zoom-out}
.lightbox.plain .lb-box:focus-visible,.lightbox.plain button:focus-visible{outline-color:#e8a652;outline-offset:2px}
.lb-bar{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:4px 14px;flex:none;color:#efe7d6;font:500 .9rem var(--sans)}
.lb-bar[hidden],.lb-hint[hidden]{display:none}
.lb-size{min-height:44px;padding:0 16px;border:2px solid #efe7d6;background:transparent;color:inherit;font:600 .95rem var(--sans);cursor:pointer}
.lb-close{position:absolute;top:8px;right:12px;width:44px;height:44px;border:0;background:transparent;color:#efe7d6;font-size:2.4rem;cursor:pointer;line-height:1}

@media (prefers-reduced-motion: reduce){
  *{transition:none!important}
  html{scroll-behavior:auto}
}

@media (max-width:860px){
  .home{grid-template-columns:minmax(0,1fr)}
  .intro-text,.home>.ledger,.home>.section{grid-column:1;grid-row:auto}
  .home>.ledger{margin-bottom:8px}
}
/* skills keep three columns on tablets; 38.75em is 620px at the default font size */
@media (min-width:621px) and (max-width:860px){
  .skill-cols{grid-template-columns:minmax(0,1.2fr) minmax(0,1fr) minmax(0,1fr);column-gap:24px} /* room for the longest group name on one line */
}
@media (max-width:38.75em){
  .skill-cols{grid-template-columns:1fr}
}
/* tablets keep the portrait beside the text; phones stack it, centred so it reads as placed rather than left over */
@media (min-width:621px) and (max-width:860px){
  .about-top,.about-top.no-portrait{grid-template-columns:minmax(0,1fr) 220px;column-gap:32px}
}
@media (max-width:620px){
  .about-top,.about-top.no-portrait{grid-template-columns:1fr}
  .about-top.no-portrait .toc{display:none}
  .about-top .portrait{max-width:240px;justify-self:center}
}
/* phones: the list comes straight after the intro and the quick facts are dropped (both GPAs and the tools are on About,
   the CMU GPA is under the name). A status line, once set, keeps the block, after the list */
@media screen and (max-width:620px){
  .home>.ledger{display:none}
  .home>.ledger.has-status{display:block;margin:0 0 32px}
}
/* tablet has the width for the ledger as a strip of columns under the intro */
@media (min-width:621px) and (max-width:860px){
  .home>.ledger{grid-row:3;margin-top:24px}
  .home>.section{grid-row:4}
  .home>.ledger dl{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:0 20px}
}
/* tablet: row 01 stacks its picture, as a shallow plate, under the summary; the labels keep the right-hand column (up to 979px: three columns leave the summary only about 300px at 861px) */
@media (min-width:621px) and (max-width:979px){
  /* small picture goes under the labels, so every title on the list starts at the same left edge */
  .row.has-thumb:not(.no-thumb){grid-template-columns:minmax(0,1fr) 240px}
  .row.has-thumb:not(.no-thumb) .txt{grid-area:1/1/3/2}
  .row.has-thumb:not(.no-thumb) .tags{grid-area:1/2}
  .row.has-thumb:not(.no-thumb) .thumb{grid-area:2/2;margin-top:8px}
  .row.plate-row{grid-template-columns:minmax(0,1fr) 240px;row-gap:12px}
  .row.plate-row .txt{grid-area:1/1}
  .row.plate-row .thumb{grid-area:2/1}
  .row.plate-row .tags{grid-area:1/2/3/3;align-self:stretch;display:flex;flex-direction:column;align-items:flex-start}
  .row .thumb.plate-thumb{width:min(100%,360px)} /* near the drawing's own shape, not a wide empty box; wide enough for a one-line caption */
  .plate-thumb svg{height:144px}
}
/* narrow tablets, landscape phones, zoomed laptops: a 240px label column left the summary under 200px at 621px,
   so number, stamp and subjects move to a line under it */
@media (min-width:621px) and (max-width:819px){
  .row.has-thumb:not(.no-thumb){grid-template-columns:minmax(0,1fr)}
  .row.has-thumb:not(.no-thumb) .txt,.row.has-thumb:not(.no-thumb) .tags,.row.has-thumb:not(.no-thumb) .thumb{grid-area:auto}
  .row.has-thumb:not(.no-thumb) .tags{order:2}
  .row.has-thumb:not(.no-thumb) .thumb{order:3;margin-top:4px}
  .row.plate-row,.row.has-thumb.no-thumb{grid-template-columns:minmax(0,1fr)}
  .row.plate-row .txt,.row.plate-row .thumb,.row.plate-row .tags{grid-area:auto}
  .row.plate-row .thumb{order:1}
  .plate-thumb svg{height:200px}
  .row p{max-width:34em}
  .row .tags,.row.plate-row .tags{order:2;display:flex;flex-direction:row;flex-wrap:wrap;align-items:center;gap:6px 14px}
  .row .tags .no,.row .tags .here,.row .tags .stamp{margin:0}
}
/* tablets: tighten the masthead so it stays on one row (a wrapped sticky header covers linked headings).
   em bounds, so a larger default font widens the range: 51.1875em is 819px and 42.4375em is 679px at 16px */
@media (min-width:621px) and (max-width:51.1875em){
  .site-header{gap:8px;padding-left:12px;padding-right:12px}
  .site-header nav{gap:0}
  .site-header nav a,.hdr-resume{padding:0 6px}
  .brand{font-size:1.05rem;gap:6px}
  .header-tools{gap:0;margin-left:0;padding-left:4px}
}
/* narrower still: keep the name and Resume; LinkedIn and GitHub are in the footer, as on phones */
@media (min-width:621px) and (max-width:42.4375em){
  .header-tools a.icon-btn{display:none}
}
/* only reached with a larger default font (34em is under 621px at 16px): the running head takes over the name */
@media (min-width:621px) and (max-width:34em){
  .brand-name{display:none}
  .crumbs .by{display:inline-flex}
  .crumbs .sep{display:inline}
  .crumbs .back{display:none}
}
@media (max-width:620px){
  body{font-size:1.0625rem}
  h1{font-size:clamp(2.1rem,10vw,2.7rem)}
  .site-header{gap:6px;padding:4px 12px}
  .brand-name{display:none}
  .crumbs .by{display:inline-flex}
  .crumbs .sep{display:inline}
  .crumbs .back{display:none}
  .site-header nav{flex:1;justify-content:center;gap:0}
  .site-header nav a{padding:0 12px;font-size:.92rem}
  .header-tools a.icon-btn,.hdr-resume{display:none}
  .home{padding:36px 16px 0}
  .lede{font-size:1.08rem}
  .subhead{font-size:.875rem}
  .section{padding:32px 16px}
  .home>.section{padding:32px 0}
  .section.about>h2{margin-top:1.3em}
  .page-head{padding:32px 16px 8px}
  .proj-hero{padding:20px 16px 4px}
  .row,.row.has-thumb{grid-template-columns:minmax(0,1fr);padding:16px 4px}
  .row.has-thumb{grid-template-columns:80px minmax(0,1fr);column-gap:14px;align-items:start}
  .row.has-thumb .thumb{width:80px;height:60px;margin-top:3px}
  .row.has-thumb:not(.no-thumb)>.txt>h3{align-self:center}
  /* thumbnail beside the title only; text, number, stamp and subjects get the full row */
  .row.has-thumb:not(.no-thumb)>.txt{display:contents}
  .row.has-thumb:not(.no-thumb)>.txt>p,.row.has-thumb:not(.no-thumb)>.tags{grid-column:1/-1}
  .row.plate-row{grid-template-columns:minmax(0,1fr)}
  .row .thumb.plate-thumb{width:100%}
  /* title and summary ahead of the lead picture, so the first screen names the project */
  .row.plate-row .thumb{order:1}
  .row.plate-row .tags{order:2}
  .header-tools{margin-left:0;padding-left:0;border-left:0}
  .row.has-thumb.no-thumb{grid-template-columns:minmax(0,1fr)}
  .row.has-thumb.no-thumb .tags{grid-column:1}
  .row .no{display:inline;margin-right:8px}
  /* number and stamp share a line; the subject tags drop below the stamp */
  .tags .stamp{display:inline-block;vertical-align:middle;max-width:calc(100% - 34px)}
  .tags .stamp~.kinds{display:block}
  .tags .here~.stamp{display:block}
  @media(min-width:360px){.tags .here~.stamp{display:inline-block;margin-left:6px;vertical-align:middle;max-width:calc(100% - 140px)}}
  .tags .stamp.s-raftar{letter-spacing:.01em}
  .tags .here{display:inline-block;margin:0 0 8px}
  .pager{grid-template-columns:1fr}
  .pager .next{text-align:left}
  .facts div{flex-basis:100%;padding:8px 0;border-bottom:1px solid var(--line)}
  .facts div:last-child,.facts div.end{border-bottom:0}
  /* an em basis, so a large default font stacks them again */
  .facts div.half{flex:1 1 7.5em;min-width:0;padding-right:10px}
  /* tighter running head: the first picture comes up the screen */
  .proj-hero .tags{margin-bottom:6px}
  .proj-hero h1{font-size:clamp(1.85rem,8.4vw,2.4rem);margin-bottom:.35em}
  .tldr{font-size:1.2rem;line-height:1.42;margin-bottom:.4em}
  .facts{margin:12px 0 20px}
  .facts-h{margin-top:12px}
  .facts-h+.facts{margin-top:0}
  .section-head{flex-wrap:wrap}
  .footer-inner{flex-direction:column;align-items:flex-start}
}
/* short phones (375x667 and down): tighten the intro so Resume stays on the first screen */
@media (max-width:620px) and (max-height:700px){
  .home{padding-top:16px}
  .home h1{margin-bottom:.3em}
  .subhead{margin-bottom:14px}
  .lede{font-size:1rem;line-height:1.5;margin-bottom:.7em}
  .actions{margin-top:12px}
}
@media (max-width:359px){.subhead{font-size:.775rem}.site-header{padding:4px 8px}.site-header nav a{padding:0 6px}.filters{gap:4px}.filter{padding:0 3px}}
/* site.js sets this when the header has wrapped anyway (very large or widely spaced reader text): a tall one scrolls away */
.site-header.tall{position:static}
/* em query: a large default font makes the wrapped header tall, so let it scroll away */
@media (max-width:19.9em){.site-header{position:static}}
/* a phone on its side has little height to spare: the header scrolls away with the page */
@media (max-height:500px) and (orientation:landscape){.site-header{position:static}html{scroll-padding-top:12px}}
/* forced colours paint transparent borders and flatten fills, which erased "where am I": restore both cues */
@media (forced-colors: active){
  .site-header nav a:not([aria-current]):not(:hover),.hdr-resume:not(:hover){border-bottom-color:Canvas}
  .filter.active{forced-color-adjust:none;background:Highlight;color:HighlightText;border-color:Highlight}
  .filter.active:focus-visible{outline-color:CanvasText}
}
/* print: always the light sheet, whatever theme is on screen */
@media print{
  :root,:root[data-theme="dark"],:root:not([data-theme="light"]){color-scheme:light;--bg:#fff;--bg2:#fff;--fg:#1a140e;--muted:#3d342a;--ink:#2b2118;--line:#b9ab8a;--card:#fff;--a1:#7d2d19;--grid:#fff}
  html{font-size:87.5%}
  body{background:#fff;min-height:0;display:block;line-height:1.4}
  .site-header{position:static}
  .site-header nav,.header-tools,.filters,.actions .btn,.pager,.toc,.skip,.hold-hint,.gif-toggle,.lightbox,.crumbs,.about .contact,.footer-links a:not(.addr){display:none!important}
  .site-footer{background:#fff;color:var(--fg);margin-top:10px;padding:6px 0}
  .site-footer{break-inside:avoid}
  .site-footer p{margin:2px 0}
  .footer-inner{flex-direction:row;align-items:baseline}
  .footer-links a{min-height:0}
  .footer-links a{color:var(--a1)}
  .footer-links a.addr::after{content:": " attr(href);white-space:pre-wrap;overflow-wrap:anywhere}
  .copyright{color:var(--muted)}
  h2,h3{break-after:avoid}
  figure,.tl-item,.row,.skill-cols{break-inside:avoid}
  /* a capped picture leaves fewer half-empty sheets */
  .project figure img,.project figure canvas.still{max-height:75mm;width:auto}
  .project figure,.project .fig-row{margin-top:1em;margin-bottom:1em}
  .section-head{break-after:avoid}
  .page-head{padding-top:14px}
  .section{padding-top:16px;padding-bottom:0}
  .about-top,.about-top.no-portrait{grid-template-columns:minmax(0,1fr) 160px;gap:24px}
  .about-top .portrait{max-width:160px}
  .section.about>h2{margin-top:.5em}
  .tl-item{padding:4px 0 0}
  .tl-item p,.tl-item ul{margin-top:.15em;margin-bottom:.15em}
  .tl-item li{margin:.1em 0}
  .skills li{padding:2px 0}
  .skill-cols .skill-group{margin-top:.6em}
  .skill-cols{grid-template-columns:repeat(3,minmax(0,1fr));gap:0 20px}
}
/* large reader text on a narrow screen (em follows the browser's font size; 19em is 304px at the default):
   thumbnails step aside, headings hyphenate and stop growing with the width */
@media (max-width:19em){
  .row.has-thumb,.row.has-thumb:not(.no-thumb){grid-template-columns:minmax(0,1fr)}
  .row.has-thumb .thumb:not(.plate-thumb){display:none}
  h1,h3,.pager strong,.row.start h3{hyphens:manual}
  h1,.home h1,.proj-hero h1{hyphens:manual;font-size:min(2.1rem,13vw)}
  h2{font-size:min(1.6rem,11vw)}
  .row h3,.row.start h3{font-size:min(1.35rem,10vw)}
  .pager{grid-template-columns:1fr}
}
"""
css = FACES + css.replace("/*DARK*/", DARK)
with open(os.path.join(OUT, "assets", "style.css"), "w") as f:
    f.write(css.strip() + "\n")

# ----------------------------------------------------------- js
js = r"""
(function(){
  var d=document, root=d.documentElement;

  // a header that has wrapped past the 80px kept clear above linked headings stops sticking
  var hd=d.querySelector('.site-header');
  if(hd&&window.ResizeObserver){new ResizeObserver(function(){hd.classList.toggle('tall',hd.offsetHeight>80);}).observe(hd);}

  // theme toggle
  var tb=d.getElementById('theme');
  if(tb){tb.addEventListener('click',function(){
    var cur=root.getAttribute('data-theme');
    if(!cur){cur=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}
    var next=cur==='dark'?'light':'dark';
    root.setAttribute('data-theme',next);
    d.querySelectorAll('meta[name=theme-color]').forEach(function(m){m.setAttribute('content',next==='dark'?'#1f1a15':'#efe7d6')});
    try{localStorage.setItem('theme',next)}catch(e){}
  });}

  // project filter, with a spoken result count
  var fs=d.querySelectorAll('.filter');
  if(fs.length){
    var rows=d.querySelectorAll('#project-list li'), empty=d.getElementById('empty'), live=d.getElementById('filter-status');
    function apply(b){
      fs.forEach(function(x){x.classList.remove('active');x.setAttribute('aria-pressed','false');});
      b.classList.add('active');b.setAttribute('aria-pressed','true');
      var f=b.getAttribute('data-filter'), shown=0;
      rows.forEach(function(c){
        var ok=f==='all'||(' '+c.getAttribute('data-tags')+' ').indexOf(' '+f+' ')>-1;
        c.hidden=!ok; if(ok){shown++;}
      });
      empty.hidden=shown>0;
      if(live){live.textContent='Showing '+shown+' of '+rows.length+' projects';}
    }
    // the chosen filter lives in the URL (#space), so it can be linked and survives Back
    function fromHash(){
      var h=location.hash.slice(1), m=null;
      fs.forEach(function(b){if(b.getAttribute('data-filter')===h){m=b;}});
      if(m){apply(m);}else if(!h){apply(fs[0]);}
    }
    fs.forEach(function(b){b.addEventListener('click',function(){
      apply(b);
      var f=b.getAttribute('data-filter');
      try{history.replaceState(null,'',f==='all'?location.pathname+location.search:'#'+f)}catch(e){}
    });});
    if(location.hash){fromHash();}
    addEventListener('hashchange',fromHash);
  }

  // resized copies fall back to the original once; only if that fails too does the image drop out.
  // "complete and no width" filters out a stale error event from the copy that was just replaced.
  function retry(i){var u=i.getAttribute('data-full');if(!u)return false;i.removeAttribute('data-full');i.src=u;return true;}
  function broken(i){return i.complete&&i.naturalWidth===0;}
  function watch(i,drop){
    function check(){if(broken(i)&&!retry(i)){drop();}}
    i.addEventListener('error',check);check();
  }

  // images that fail to load (e.g. a dead hotlink) drop out instead of leaving empty boxes
  function gone(i){var f=i.closest('figure');
    // equations and tables carry the argument: leave a link in their place so no heading or lead-in is left empty
    if(f&&f.classList.contains('plain')){var a=i.closest('a');if(a&&!a.classList.contains('open-img')){a.className='open-img';a.removeAttribute('tabindex');a.removeAttribute('aria-hidden');a.appendChild(d.createTextNode(i.alt+' (open image)'));}return;}
    if(f){f.classList.add('broken-fig');var q=f.previousElementSibling;if(q&&q.tagName==='P'&&/:\s*$/.test(q.textContent)){q.hidden=true;}var r=f.parentNode;if(r&&r.classList.contains('fig-row')&&!r.querySelector('figure:not(.broken-fig)')){r.style.display='none';}}}
  d.querySelectorAll('.about-top .portrait').forEach(function(i){
    function nop(){
      // arriving by a link to a section: keep the picture's space, so the heading does not move under the header
      if(location.hash){i.style.visibility='hidden';return;}
      i.parentNode.classList.add('no-portrait');
    }
    watch(i,nop);
  });
  d.querySelectorAll('.row .thumb img').forEach(function(i){
    function nt(){var t=i.parentNode;var a=i.closest('.row');if(a){a.classList.add('no-thumb');}}
    watch(i,nt);
  });
  d.querySelectorAll('.project figure img').forEach(function(i){
    var za=i.closest('a.zoom');
    function hold(){if(za){za.setAttribute('tabindex','-1');za.setAttribute('aria-hidden','true');}}
    function free(){if(za){za.removeAttribute('tabindex');za.removeAttribute('aria-hidden');}}
    if(i.complete&&i.naturalWidth>0){return;}
    hold();
    if(za){za.classList.add('wait');}
    i.addEventListener('load',function(){if(za){za.classList.remove('wait');}free();});
    watch(i,function(){hold();gone(i);});
  });

  // animated GIFs get a Pause button: pausing swaps in a canvas holding the first frame
  // (drawing an animated image to a canvas paints its first frame). Reduced motion starts paused.
  d.querySelectorAll('.project figure img[src$=".gif"]').forEach(function(i){
    var f=i.closest('figure'), still=null, b=null;
    function play(){if(still){still.remove();still=null;}i.style.display='';b.textContent='Pause';b.setAttribute('aria-label','Pause animation: '+i.alt);}
    function pause(){
      var c=d.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;
      var x=c.getContext('2d');if(!x){return;}x.drawImage(i,0,0);
      c.className='still';c.setAttribute('role','img');c.setAttribute('aria-label',i.alt+' (paused, first frame)');
      i.parentNode.insertBefore(c,i);i.style.display='none';still=c;b.textContent='Play';b.setAttribute('aria-label','Play animation: '+i.alt);
    }
    function ready(){
      if(b||!i.naturalWidth){return;}
      b=d.createElement('button');b.type='button';b.className='gif-toggle';
      f.appendChild(b);play();
      b.addEventListener('click',function(){if(still){play();}else{pause();}});
      if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches){pause();}
    }
    if(i.complete){ready();}else{i.addEventListener('load',ready);}
  });

  // Hasselhoff stamp: tap or hold it and the 99 seconds run down. Static for reduced motion.
  var st=d.querySelector('.facts div.stamped dd');
  if(st&&!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)){
    var dd=st,orig=dd.textContent,tm=null,rest=null,left=99,press=null,ended=0;st=d.createElement('button');st.type='button';st.textContent=orig;dd.textContent='';dd.appendChild(st);
    function stop(){clearInterval(tm);clearTimeout(rest);tm=rest=null;st.textContent=orig;}
    function go(){stop();left=99;tm=setInterval(function(){left-=1;st.textContent=left?left+'\u00a0seconds':'Time’s up';if(!left){clearInterval(tm);tm=null;if(!press){rest=setTimeout(stop,2000);}}},100);}
    // a quick press leaves the clock running and the next one resets it; a long press runs it only while held
    function down(){if(press){return;}press={at:Date.now(),was:!!(tm||rest)};if(!press.was){go();}}
    function up(){if(!press){return;}var p=press;press=null;ended=Date.now();if(p.was||ended-p.at>=350){stop();}else if(!tm){rest=setTimeout(stop,2000);}}
    function cancel(){if(press){press=null;ended=Date.now();stop();}}
    var hint=d.createElement('span');hint.className='hold-hint';hint.id='clock-hint';hint.textContent='Tap or hold the stamp to run the clock, ten times fast.';st.setAttribute('aria-describedby',hint.id);
    var more=d.createElement('span');more.className='sr-only';more.textContent=' Press again to reset.';hint.appendChild(more);dd.parentNode.appendChild(hint);
    st.addEventListener('contextmenu',function(e){e.preventDefault();});
    st.addEventListener('pointerdown',function(e){if(!e.button){down();}});
    st.addEventListener('pointerup',up);
    ['pointerleave','pointercancel'].forEach(function(n){st.addEventListener(n,cancel);});
    st.addEventListener('keydown',function(e){if(e.key===' '||e.key==='Enter'){e.preventDefault();if(!e.repeat){down();}}});
    st.addEventListener('keyup',function(e){if(e.key===' '||e.key==='Enter'){e.preventDefault();up();}});
    // assistive tools often send only a click; clicks that trail a handled press are ignored
    st.addEventListener('click',function(){if(press||Date.now()-ended<400){return;}if(tm||rest){stop();}else{go();}});
    st.addEventListener('blur',function(){press=null;stop();});
  }

  // image lightbox: figure images are real links to the full image, so they work without JS.
  // On phones, or whenever the overlay could not show the image at least as large as the page does,
  // the link is left alone: the browser opens the full file, pinch-zoom works and Back returns.
  function roomy(im){
    // equations and tables always use the overlay: a bare transparent PNG can open as black ink on a dark page
    if(im&&im.closest('figure.plain'))return true;
    if(matchMedia('(max-width:620px)').matches)return false;
    if(!im||!im.naturalWidth)return true;
    var cs=getComputedStyle(im), shown=im.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
    var fit=Math.min(innerWidth-20, im.naturalWidth, (innerHeight-124)*im.naturalWidth/im.naturalHeight);
    return fit>=shown-1;
  }
  var lb=d.getElementById('lightbox');
  if(lb){
    var lbi=lb.querySelector('img'), box=lb.querySelector('.lb-box'), closeBtn=lb.querySelector('.lb-close'),
        bar=lb.querySelector('.lb-bar'), sizeBtn=lb.querySelector('.lb-size'), hint=lb.querySelector('.lb-hint'),
        opener=null, plain=false, actual=false, pushed=false, leaving=false;
    function pans(){return box.scrollWidth>box.clientWidth+1||box.scrollHeight>box.clientHeight+1;}
    // offer "Actual size" only when fitting had to shrink the image; say how to move only when there is more to see
    function layout(){
      if(lb.hidden||!plain){bar.hidden=true;return;}
      if(!actual){var more=lbi.naturalWidth>0&&Math.min(lbi.naturalWidth+24,1200)>lbi.getBoundingClientRect().width+1;bar.hidden=!more;lb.classList.toggle('zoomable',more);}
      else{bar.hidden=false;}
      sizeBtn.textContent=actual?'Fit to screen':'Actual size';
      hint.hidden=!(actual&&pans());
      if(actual&&pans()){box.tabIndex=0;box.setAttribute('role','group');box.setAttribute('aria-label','Image, scrollable');}
      else{box.removeAttribute('tabindex');box.removeAttribute('role');box.removeAttribute('aria-label');}
    }
    function size(on){actual=on;lb.classList.toggle('actual',on);box.scrollTop=0;box.scrollLeft=0;layout();}
    // the open overlay owns one history entry, so the phone's Back button closes it instead of leaving the page
    function links(){return [].slice.call(d.querySelectorAll('.project a.zoom'));}
    function mark(){try{history.pushState({lb:1,i:links().indexOf(opener)},'');pushed=true;}catch(e){pushed=false;}}
    function show(a){var im=a.querySelector('img');opener=a;lbi.src=a.href;lbi.alt=im?im.alt:'';
      plain=!!a.closest('figure.plain');lb.classList.toggle('plain',plain);lb.classList.remove('zoomable');
      lb.hidden=false;inert(true);size(false);closeBtn.focus({preventScroll:true});}
    function inert(on){[].forEach.call(d.body.children,function(el){if(el!==lb){el.inert=on;}});}
    function hide(){lb.hidden=true;inert(false);if(opener){opener.focus({preventScroll:true});opener=null;}}
    function close(){hide();if(pushed){pushed=false;leaving=true;history.back();}}
    addEventListener('popstate',function(){
      if(leaving){leaving=false;if(!lb.hidden){mark();}return;}
      var s=history.state;
      if(!lb.hidden){if(!(s&&s.lb)){pushed=false;hide();}}
      // Forward onto the overlay's entry: show that image again, so the next Back has something to close
      else if(s&&s.lb){var a=links()[s.i];if(a){pushed=true;show(a);}else{leaving=true;history.back();}}
    });
    // reloaded while the overlay was open: drop its leftover entry so Back is not a dead press
    if(history.state&&history.state.lb){leaving=true;history.back();}
    lbi.addEventListener('load',layout);
    addEventListener('resize',layout);
    d.addEventListener('click',function(e){
      var a=e.target.closest&&e.target.closest('.project a.zoom');
      if(a){if(!roomy(a.querySelector('img'))){return;}e.preventDefault();show(a);if(!leaving){mark();}}
      else if(lb.hidden){return;}
      // a pan or stray tap must not dismiss an equation; only Close, Escape or Back do
      else if(!plain||e.target.closest('.lb-close')){close();}
      else if(e.target.closest('.lb-size')||(e.target===lbi&&!bar.hidden)){size(!actual);}
    });
    d.addEventListener('keydown',function(e){
      if(lb.hidden)return;
      if(e.key==='Escape'){close();}
      else if(e.key==='Tab'){e.preventDefault();
        var stops=[closeBtn];if(!bar.hidden){stops.push(sizeBtn);}if(box.hasAttribute('tabindex')){stops.push(box);}
        var n=stops.indexOf(d.activeElement)+(e.shiftKey?-1:1);stops[(n+stops.length)%stops.length].focus();}
    });
  }
})();
"""
with open(os.path.join(OUT, "assets", "site.js"), "w") as f:
    f.write(js.strip() + "\n")

# GitHub Pages serves 404.html at whatever URL was missing, including nested ones, so relative
# links would break there: inline the stylesheet and make site links root-relative.
ROOT = "/" + BASE.split("/", 3)[3]
with open(os.path.join(OUT, "404.html")) as f:
    nf = f.read()
nf = nf.replace('<link rel="stylesheet" href="assets/style.css">', "<style>" + css.strip().replace("url(fonts/", f"url({ROOT}assets/fonts/") + "</style>")
# every relative link: anything without a scheme that does not start with "/" or "#"
nf = re.sub(r'(href|src)="(?![a-z]+:|/|#)([^"]*)"', lambda m: f'{m[1]}="{ROOT}{"" if m[2] == "index.html" else m[2]}"', nf)
with open(os.path.join(OUT, "404.html"), "w") as f:
    f.write(nf)

print("built", len(os.listdir(OUT)), "files in", OUT)
