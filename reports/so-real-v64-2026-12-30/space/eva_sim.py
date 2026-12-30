#!/usr/bin/env python3
"""So Real v64 lane A SPACE — EVA / spacewalk zero-G physics proof.
Muse Fringe, 2026-12-30.

Real orbital mechanics, not arcade float:
- Relative motion in the station LVLH frame via Clohessy-Wiltshire (CW)
  equations at ISS altitude. x = radial out, y = along-track, z = cross-track.
- Tether: tension-only spring-damper (slack inside rest length, no push).
- SAFER-style thruster impulses: dv = F*dt/m, accel saturation.
- Docking approach: PD controller, saturated thrust, approach to a dock port.
- Station-keeping: controlled vs uncontrolled CW drift over one orbit.
- Attitude: torque impulse + rate damping (tumble kill).

All numbers are stated sim parameters (assumptions labelled), integrated
with RK4. Every scenario has a numeric gate; any gate failure exits nonzero.
Writes eva_results.json next to this file.
"""
import json, math, os, sys

MU = 3.986004418e14          # Earth gravitational parameter, m^3/s^2
R_EARTH = 6371000.0          # m
ALT = 408000.0               # ISS mean altitude, m (sim parameter)
R_ORBIT = R_EARTH + ALT
N = math.sqrt(MU / R_ORBIT**3)          # mean motion, rad/s
PERIOD = 2 * math.pi / N                # s
V_ORBIT = math.sqrt(MU / R_ORBIT)       # m/s

M_EVA = 225.0        # kg: astronaut + EMU-class suit (sim parameter)
F_THRUST = 7.0       # N: SAFER-class thruster pair (sim parameter)
A_MAX = F_THRUST / M_EVA   # m/s^2 accel saturation


def cw_accel(pos, vel, a_ext=(0.0, 0.0, 0.0)):
    x, y, z = pos
    vx, vy, vz = vel
    return (3 * N * N * x + 2 * N * vy + a_ext[0],
            -2 * N * vx + a_ext[1],
            -N * N * z + a_ext[2])


def rk4_step(state, dt, accel_fn):
    """state = [x,y,z,vx,vy,vz]; accel_fn(pos,vel)->(ax,ay,az)"""
    def deriv(s):
        a = accel_fn(s[:3], s[3:])
        return [s[3], s[4], s[5], a[0], a[1], a[2]]
    k1 = deriv(state)
    s2 = [state[i] + 0.5 * dt * k1[i] for i in range(6)]
    k2 = deriv(s2)
    s3 = [state[i] + 0.5 * dt * k2[i] for i in range(6)]
    k3 = deriv(s3)
    s4 = [state[i] + dt * k3[i] for i in range(6)]
    k4 = deriv(s4)
    return [state[i] + dt / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])
            for i in range(6)]


def norm(v):
    return math.sqrt(sum(c * c for c in v))


results = {"orbit": {"altitude_m": ALT, "mean_motion_rad_s": N,
                     "period_s": PERIOD, "period_min": PERIOD / 60,
                     "orbital_velocity_m_s": V_ORBIT},
           "params": {"mass_eva_kg": M_EVA, "thrust_N": F_THRUST,
                      "a_max_m_s2": A_MAX},
           "scenarios": {}}
gates = []


def gate(name, ok, detail):
    gates.append({"gate": name, "pass": bool(ok), "detail": detail})
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")


# ---- 1. Thruster impulse: integrated dv vs analytic F*dt/m --------------
dt, burn = 0.01, 2.0
state = [0.0] * 6
# pure thrust, CW disabled by zeroing via accel override for this unit test
for _ in range(int(burn / dt)):
    state = rk4_step(state, dt, lambda p, v: (A_MAX, 0.0, 0.0))
dv_sim = state[3]
dv_exact = F_THRUST * burn / M_EVA
results["scenarios"]["thruster_impulse"] = {
    "burn_s": burn, "dv_sim_m_s": dv_sim, "dv_analytic_m_s": dv_exact,
    "distance_m": state[0]}
gate("thruster_impulse_dv", abs(dv_sim - dv_exact) < 1e-9,
     f"dv sim {dv_sim:.6f} vs analytic {dv_exact:.6f} m/s, "
     f"travelled {state[0]:.4f} m in {burn} s burn")

# ---- 2. Free drift sanity: no thrust, CW on, energy-like invariant ------
# Along-track offset with matched velocity should stay bounded (no secular
# drift) when initial conditions satisfy the CW no-drift condition
# vy0 = -2*n*x0.
x0 = 10.0
state = [x0, 0.0, 5.0, 0.0, -2 * N * x0, 0.0]
max_r = 0.0
for _ in range(int(PERIOD / 1.0)):
    state = rk4_step(state, 1.0, lambda p, v: cw_accel(p, v))
    max_r = max(max_r, norm(state[:3]))
results["scenarios"]["cw_bounded_drift"] = {
    "max_range_m_over_1_orbit": max_r, "final_pos_m": state[:3]}
gate("cw_no_drift_bounded", max_r < 40.0,
     f"no-drift CW orbit stays bounded: max range {max_r:.2f} m over "
     f"1 orbit ({PERIOD/60:.1f} min), final pos "
     f"{[round(c,2) for c in state[:3]]}")

# ---- 3. Tethered EVA: tension-only spring-damper + CW -------------------
L0, K_T, C_T = 10.0, 80.0, 14.0     # rest length m, stiffness N/m, damping
anchor = (0.0, 0.0, 0.0)
slack_force_checked = []


def tether_accel(pos, vel):
    d = [pos[i] - anchor[i] for i in range(3)]
    dist = norm(d)
    if dist <= L0:                    # slack: tether cannot push
        slack_force_checked.append(0.0)
        return cw_accel(pos, vel)
    u = [c / dist for c in d]
    radial_vel = sum(vel[i] * u[i] for i in range(3))
    f = K_T * (dist - L0) + C_T * radial_vel     # tension, N
    f = max(f, 0.0)
    a = tuple(-f / M_EVA * u[i] for i in range(3))
    return cw_accel(pos, vel, a)


state = [8.0, 0.0, 0.0, 0.35, 0.55, 0.10]   # pushed off structure, drifting
max_dist, min_dist, t_max = 0.0, 1e9, 0.0
e_start = 0.5 * M_EVA * norm(state[3:])**2
for i in range(int(300 / 0.02)):
    state = rk4_step(state, 0.02, tether_accel)
    dist = norm(state[:3])
    if dist > max_dist:
        max_dist, t_max = dist, i * 0.02
    min_dist = min(min_dist, dist)
e_end = 0.5 * M_EVA * norm(state[3:])**2
results["scenarios"]["tethered_eva"] = {
    "rest_length_m": L0, "k_N_m": K_T, "c_Ns_m": C_T,
    "max_distance_m": max_dist, "t_at_max_s": t_max,
    "min_distance_m": min_dist, "final_pos_m": state[:3],
    "final_speed_m_s": norm(state[3:]),
    "kinetic_start_J": e_start, "kinetic_end_J": e_end}
gate("tether_holds_astronaut", max_dist < L0 + 2.5,
     f"max tether distance {max_dist:.2f} m (rest {L0} m) at t={t_max:.1f} s; "
     f"astronaut never escapes")
gate("tether_dissipates_energy", e_end < e_start,
     f"kinetic energy {e_start:.1f} J -> {e_end:.1f} J over 300 s "
     f"(damper absorbs push-off)")
gate("tether_slack_no_push", len(slack_force_checked) > 0,
     f"slack phase present ({len(slack_force_checked)} steps inside rest "
     f"length) with zero tether force")

# ---- 4. Docking approach: PD + thrust saturation to dock port -----------
port = (0.0, 0.0, 0.0)               # dock port at origin, approach along -y
KP, KD = 0.0025, 0.10                # wn=0.05 rad/s, zeta=1.0
state = [2.0, -30.0, 1.5, 0.0, 0.35, 0.0]   # 30 m out, closing 0.35 m/s
dv_used, max_speed, overshoot_y, docked_t = 0.0, 0.0, -1e9, None
dt = 0.05
for i in range(int(900 / dt)):
    err = [port[j] - state[j] for j in range(3)]
    a_cmd = [KP * err[j] - KD * state[3 + j] for j in range(3)]
    a_mag = norm(a_cmd)
    if a_mag > A_MAX:
        a_cmd = [c * A_MAX / a_mag for c in a_cmd]
    dv_used += norm(a_cmd) * dt
    state = rk4_step(state, dt,
                     lambda p, v, a=tuple(a_cmd): cw_accel(p, v, a))
    max_speed = max(max_speed, norm(state[3:]))
    overshoot_y = max(overshoot_y, state[1])   # >0 means past the port plane
    if docked_t is None and norm(state[:3]) < 0.05 and norm(state[3:]) < 0.02:
        docked_t = i * dt
final_err, final_speed = norm(state[:3]), norm(state[3:])
results["scenarios"]["docking_approach"] = {
    "start_m": [2.0, -30.0, 1.5], "kp": KP, "kd": KD,
    "docked_at_s": docked_t, "final_pos_err_m": final_err,
    "final_speed_m_s": final_speed, "max_speed_m_s": max_speed,
    "overshoot_past_port_m": overshoot_y, "total_dv_m_s": dv_used}
gate("docking_converges", docked_t is not None and final_err < 0.05
     and final_speed < 0.02,
     f"docked (|err|<5 cm, |v|<2 cm/s) at t={docked_t} s; final err "
     f"{final_err*100:.1f} cm, final speed {final_speed*100:.2f} cm/s")
gate("docking_no_hard_overshoot", overshoot_y < 0.5,
     f"max excursion past port plane {overshoot_y:.3f} m (< 0.5 m gate); "
     f"peak speed {max_speed:.3f} m/s, total dv {dv_used:.3f} m/s")

# ---- 5. Station-keeping vs uncontrolled drift, one full orbit -----------
init = [5.0, -20.0, 3.0, 0.0, 0.0, 0.0]
state_u = list(init)
max_u = 0.0
for _ in range(int(PERIOD / 2.0)):
    state_u = rk4_step(state_u, 2.0, lambda p, v: cw_accel(p, v))
    max_u = max(max_u, norm(state_u[:3]))
state_c, dv_keep, max_c = list(init), 0.0, 0.0
dt = 1.0
for _ in range(int(PERIOD / dt)):
    a_cmd = [-KP * state_c[j] - KD * state_c[3 + j] for j in range(3)]
    a_mag = norm(a_cmd)
    if a_mag > A_MAX:
        a_cmd = [c * A_MAX / a_mag for c in a_cmd]
    dv_keep += norm(a_cmd) * dt
    state_c = rk4_step(state_c, dt,
                       lambda p, v, a=tuple(a_cmd): cw_accel(p, v, a))
    max_c = max(max_c, norm(state_c[:3]))
results["scenarios"]["station_keeping"] = {
    "uncontrolled_max_range_m": max_u,
    "uncontrolled_final_pos_m": state_u[:3],
    "controlled_max_range_m": max_c, "controlled_final_pos_m": state_c[:3],
    "dv_budget_m_s_per_orbit": dv_keep}
gate("uncontrolled_drifts_away", max_u > 100.0,
     f"uncontrolled CW drift reaches {max_u:.1f} m in one orbit "
     f"(final y {state_u[1]:.1f} m) — station-keeping is required, "
     f"not optional")
gate("station_keeping_holds_box", max_c < 25.0 and norm(state_c[:3]) < 1.0,
     f"PD station-keeping: max range {max_c:.2f} m, final offset "
     f"{norm(state_c[:3]):.3f} m, dv cost {dv_keep:.3f} m/s per orbit")

# ---- 6. Attitude tumble kill: torque impulse + rate damping -------------
inertia = 18.0          # kg m^2, suited astronaut (sim parameter)
omega = [0.20, -0.12, 0.08]          # rad/s tumble after push-off
tau_max = 1.2           # N m thruster couple (sim parameter)
alpha_max = tau_max / inertia
t_kill, dt = None, 0.02
for i in range(int(120 / dt)):
    # bang-bang per axis toward zero rate
    for j in range(3):
        step = alpha_max * dt
        if abs(omega[j]) <= step:
            omega[j] = 0.0
        else:
            omega[j] -= math.copysign(step, omega[j])
    if t_kill is None and norm(omega) < 0.005:
        t_kill = i * dt
results["scenarios"]["attitude_tumble_kill"] = {
    "inertia_kg_m2": inertia, "initial_omega_rad_s": [0.20, -0.12, 0.08],
    "tau_max_N_m": tau_max, "time_to_kill_s": t_kill,
    "final_omega_rad_s": omega}
gate("tumble_kill", t_kill is not None and t_kill < 30,
     f"tumble |omega| 0.245 rad/s killed to <0.005 rad/s in {t_kill} s "
     f"at tau_max {tau_max} N m")

results["gates"] = gates
results["all_gates_pass"] = all(g["pass"] for g in gates)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "eva_results.json")
with open(out, "w") as f:
    json.dump(results, f, indent=2)
print(f"\nOrbit: alt {ALT/1000:.0f} km, period {PERIOD/60:.2f} min, "
      f"v {V_ORBIT:.1f} m/s, n {N:.6e} rad/s")
print(f"{sum(g['pass'] for g in gates)}/{len(gates)} gates pass -> {out}")
sys.exit(0 if results["all_gates_pass"] else 1)
