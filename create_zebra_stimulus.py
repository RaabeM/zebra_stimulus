import zebranoise
import os

# Allen settings 
# https://github.com/AllenNeuralDynamics/openscope-community-predictive-processing/blob/main/code/stimulus-control/src/Mindscope/movies/2025_09_30_predictive_processing_community_project_generating_zebra_noise.py
# zebranoise.zebra_noise("final_allen_screen_tscale_30_scale_1.0.mp4",
#                        xsize=1068, ysize=845, tdur=tdur_final, levels=10,
#                        xyscale=.2, tscale=30, fps=30, seed=0, xscale=1.0, yscale=1.0)


settings = {
    "xsize": 2560,
    "ysize": 1440,
    "tdur": 60 * 5,  # 5 mins
    "fps": 150,  # 100/150
    "seed": 0,
    "levels": 10,
    "xyscale": 0.2,
    "tscale": 30,
    "xscale": 1.0,
    "yscale": 1.0,
}

file_dir = './output/'
filename = 'zebra-stimulus_'
for k, v in settings.items():
    filename += f"{k}-{v}_"
filename = filename[:-1]  # remove trailing underscore
filename += ".mp4"
filename = os.path.join(file_dir, filename)
print(filename) 

if not os.path.isdir(file_dir):
    os.makedirs(file_dir, exist_ok=True)

zebranoise.zebra_noise(filename, **settings)