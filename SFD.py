from vispy import app
app.use_app("pyqt6")

import numpy as np
from vispy import scene

canvas = scene.SceneCanvas(keys='interactive', bgcolor='black', size=(1200,800), show=True)
view = canvas.central_widget.add_view()
view.camera = 'turntable'
view.camera.distance = 180

# --- Star Field ---
num_stars = 4000
stars = np.random.uniform(-120,120,(num_stars,3))
star_sizes = np.random.uniform(2,6,num_stars)

star_colors=[]
for i in range(num_stars):
    r=np.random.rand()
    if r<0.25:
        star_colors.append((1.0,0.85,0.2,1.0))
    elif r<0.6:
        star_colors.append((1,1,1,0.9))
    else:
        star_colors.append((0.6,0.7,1,0.8))
star_colors=np.array(star_colors)

star_vis = scene.visuals.Markers(parent=view.scene)
star_vis.set_data(stars, face_color=star_colors, size=star_sizes)

star_vel = np.random.uniform(-0.002,0.002,stars.shape)
star_mass = np.random.uniform(0.5,3.0,num_stars)

# --- PREO ---
pos = np.array([0.,0.,0.])
vel = np.array([0.9,0.4,0.2])
vel = vel/np.linalg.norm(vel)

max_points = 6000
trail = np.zeros((max_points,3))
trail_vis = scene.visuals.Markers(parent=view.scene)

idx=0

def update(event):
    global pos, idx, trail, stars, star_vel

    pos += vel
    trail[idx % max_points] = pos
    idx += 1

    diff = stars - pos
    dist = np.linalg.norm(diff, axis=1) + 0.1
    force = -0.02 * (diff.T / dist**3).T

    star_vel += force * star_mass[:,None]
    stars += star_vel

    trail_vis.set_data(trail[:min(idx,max_points)],
                       face_color=(1,0.4,0,0.9), size=4)

    star_vis.set_data(stars, face_color=star_colors, size=star_sizes)

timer = app.Timer(interval=0.016, connect=update, start=True)
app.run()