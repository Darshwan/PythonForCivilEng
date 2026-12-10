# Normal stresses σ_ⅹ, σ_y = positive = tension, negative = compression.
# Shear stress τ_xy: positive = counterclockwise on the +x face and clockwise on the +y face.
# Angle ϴ: rotation of the element axes (in degrees).

import numpy as np
import csv

def mohr(sigmaX, sigmaY, tauXY, thetaDeg):
    """Return rotated normal and shear stresses (sigmaXp, sigmaYp, tauYp)."""
    c = (sigmaX + sigmaY) / 2 #Center of Circle
    a = (sigmaX - sigmaY) / 2 
    R = np.hypot(a, tauXY) # radius of cicle
    phi = np.arctan2(tauXY, a) #angle of point A on the circle

    #Stress Transformation Equations
    sigmaXp = c + a * np.cos(2*np.radians(thetaDeg)) + tauXY * np.sin(2 * np.radians(thetaDeg))
    sigmaYp = c - a * np.cos(2 * np.radians(thetaDeg)) - tauXY * np.sin(2 * np.radians(thetaDeg))
    tauP = -a * np.sin(2*np.radians(thetaDeg)) + tauXY * np.cos(2*np.radians(thetaDeg))
    thetaP = np.degrees(phi / 2)
    return dict(c=c, R=R, s1=c+R, s2=c-R, tauMax=R, sigmaXp=sigmaXp, sigmaYp=sigmaYp, tauP=tauP, thetaP=thetaP) 

def save_csv(filename, sx, sy, txy, step=1.0):
    """Sweep theta from -90 to +90 degrees and write stress results to CSV."""
    angles = np.arange(-90.0, 90.0 + 0.5 * step, step)
    fieldnames = ["theta_deg", "sx_p", "sy_p", "t_p", "s1", "s2", "tmax"]

    with open(filename, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for th in angles:
            res = mohr(sx, sy, txy, float(th))
            writer.writerow({
                "theta_deg": float(th),
                "sx_p": res["sx_p"],
                "sy_p": res["sy_p"],
                "t_p": res["t_p"],
                "s1": res["s1"],
                "s2": res["s2"],
                "tmax": res["tmax"],
            })

    return filename

if __name__ == "__main__":
    res = mohr(80, -20, 30, 30)
    # Mapping the Dictionary
    for k, v in res.items():
        print(f"{k}: {v:.4f}")
