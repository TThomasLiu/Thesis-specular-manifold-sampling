import os
from subprocess import PIPE, run
from tracemalloc import start

try:
    os.mkdir('results')
except:
    pass
try:
    os.mkdir('results/animations')
except:
    pass
try:
    os.mkdir('results/animations/5steps')
except:
    pass
try:
    os.mkdir('results/animations/5steps/visnet')
except:
    pass
try:
    os.mkdir('results/animations/misc_obj')
except:
    pass
try:
    os.mkdir('results/animations/misc_obj/visnet')
except:
    pass
try:
    os.mkdir('results/animations/misc_obj/allmoving')
except:
    pass
try:
    os.mkdir('results/animations/misc_obj/allmoving/visnet')
except:
    pass
try:
    os.mkdir('results/animations/misc_obj/allmoving/snapshot')
except:
    pass
try:
    os.mkdir('results/animations/misc_obj/allmoving/sms')
except:
    pass
try:
    os.mkdir('results/animations/misc_obj/log')
except:
    pass

def run_cmd(command, name):
    print("Render {} ..".format(name))
    result = run(command, stdout=PIPE, stderr=PIPE, universal_newlines=True, shell=True)
    log_str = result.stdout
    with open('results/animations/{}_log.txt'.format(name), 'w') as file:
        file.write(log_str)

# 5 min for all methods that we want to compare
# timeout = 5*60
timeout = 50*60*60
# timeout = 5
# timeout = 30

block_size = 1024
# block_size = 512

# ==============================================================
# move light angle gt
angles = [25]
for angle in angles:
    name = "slab_sms_{}deg_100spp".format(angle)
    cmd = "mitsuba "
    cmd += "slab_visnet_sms.xml "
    cmd += "-o results/animations/5steps/{}.exr ".format(name)
    cmd += "-Dspp=100 "
    cmd += "-Dlight_angle={} ".format(angle)
    cmd += "-Dsamples_per_pass=1 "
    cmd += "-Dcaustics_biased=false "
    cmd += "-Dvisnet_enable=false "
    cmd += "-Dblock_size={} ".format(block_size)
    cmd += "-Dtimeout={} ".format(timeout)
    # run_cmd(cmd, name)
    name = "slab_visnet_sms_{}deg_100spp".format(angle)
    cmd = "mitsuba "
    cmd += "slab_visnet_sms.xml "
    cmd += "-o results/animations/5steps/{}.exr ".format(name)
    cmd += "-Dspp=100 "
    cmd += "-Dlight_angle={} ".format(angle)
    cmd += "-Dsamples_per_pass=1 "
    cmd += "-Dcaustics_biased=false "
    cmd += "-Dmodel_device=gpu "
    cmd += "-Dvisnet_enable=true "
    cmd += "-Dvisnet_rr_threshold=0.1 "
    cmd += "-Dvisnet_threshold=0.4 "
    cmd += "-Dblock_size={} ".format(block_size)
    cmd += "-Dtimeout={} ".format(timeout)
    # run_cmd(cmd, name)
    name = "slab_sms_{}deg_5min".format(angle)
    cmd = "mitsuba "
    cmd += "slab_visnet_sms.xml "
    cmd += "-o results/animations/5steps/{}.exr ".format(name)
    cmd += "-Dspp=99999999 "
    cmd += "-Dlight_angle={} ".format(angle)
    cmd += "-Dsamples_per_pass=1 "
    cmd += "-Dcaustics_biased=false "
    cmd += "-Dvisnet_enable=false "
    cmd += "-Dblock_size={} ".format(block_size)
    cmd += "-Dtimeout={} ".format(300)
    # run_cmd(cmd, name)
    name = "slab_visnet_sms_{}deg_5min".format(angle)
    cmd = "mitsuba "
    cmd += "slab_visnet_sms.xml "
    cmd += "-o results/animations/5steps/{}.exr ".format(name)
    cmd += "-Dspp=99999999 "
    cmd += "-Dlight_angle={} ".format(angle)
    cmd += "-Dsamples_per_pass=1 "
    cmd += "-Dcaustics_biased=false "
    cmd += "-Dmodel_device=gpu "
    cmd += "-Dvisnet_enable=true "
    cmd += "-Dvisnet_rr_threshold=0.1 "
    cmd += "-Dvisnet_threshold=0.4 "
    cmd += "-Dblock_size={} ".format(block_size)
    cmd += "-Dtimeout={} ".format(300)
    # run_cmd(cmd, name)

# ===============================================================
# angles = [-50, -25, 0, 25, 50]
xes = [0]
Y = 0.3
# for angle in angles:
for x in xes:
    angle = -45
    name = "slab_sms_miscobj_x{}_100spp".format(x)
    cmd = "mitsuba "
    cmd += "slab_objocclude_visnet_sms.xml "
    cmd += "-o results/animations/misc_obj/visnet/{}.exr ".format(name)
    cmd += "-Dspp=100 "
    cmd += "-Dmiscobj_angle={} ".format(angle)
    cmd += "-Dmiscobj_x={} ".format(x)
    cmd += "-Dmiscobj_y={} ".format(Y)
    cmd += "-Dsamples_per_pass=1 "
    cmd += "-Dcaustics_biased=false "
    cmd += "-Dvisnet_enable=false "
    cmd += "-Dblock_size={} ".format(block_size)
    cmd += "-Dtimeout={} ".format(timeout)
    # run_cmd(cmd, name)
    name = "slab_visnet_sms_miscobj_x{}_100spp".format(x)
    cmd = "mitsuba "
    cmd += "slab_objocclude_visnet_sms.xml "
    cmd += "-o results/animations/misc_obj/visnet/{}.exr ".format(name)
    cmd += "-Dspp=100 "
    cmd += "-Dmiscobj_angle={} ".format(angle)
    cmd += "-Dmiscobj_x={} ".format(x)
    cmd += "-Dmiscobj_y={} ".format(Y)
    cmd += "-Dsamples_per_pass=1 "
    cmd += "-Dcaustics_biased=false "
    cmd += "-Dmodel_device=gpu "
    cmd += "-Dvisnet_enable=true "
    cmd += "-Dvisnet_rr_threshold=0.1 "
    cmd += "-Dvisnet_threshold=0.4 "
    cmd += "-Dblock_size={} ".format(block_size)
    cmd += "-Dtimeout={} ".format(timeout)
    # run_cmd(cmd, name)
    name = "slab_sms_miscobj_x{}_5min".format(x)
    cmd = "mitsuba "
    cmd += "slab_objocclude_visnet_sms.xml "
    cmd += "-o results/animations/misc_obj/visnet/{}.exr ".format(name)
    cmd += "-Dspp=99999999 "
    cmd += "-Dmiscobj_angle={} ".format(angle)
    cmd += "-Dmiscobj_x={} ".format(x)
    cmd += "-Dmiscobj_y={} ".format(Y)
    cmd += "-Dsamples_per_pass=1 "
    cmd += "-Dcaustics_biased=false "
    cmd += "-Dvisnet_enable=false "
    cmd += "-Dblock_size={} ".format(block_size)
    cmd += "-Dtimeout={} ".format(300)
    # run_cmd(cmd, name)
    name = "slab_visnet_sms_miscobj_x{}_5min".format(x)
    cmd = "mitsuba "
    cmd += "slab_objocclude_visnet_sms.xml "
    cmd += "-o results/animations/misc_obj/visnet/{}.exr ".format(name)
    cmd += "-Dspp=99999999 "
    cmd += "-Dmiscobj_angle={} ".format(angle)
    cmd += "-Dmiscobj_x={} ".format(x)
    cmd += "-Dmiscobj_y={} ".format(Y)
    cmd += "-Dsamples_per_pass=1 "
    cmd += "-Dcaustics_biased=false "
    cmd += "-Dmodel_device=gpu "
    cmd += "-Dvisnet_enable=true "
    cmd += "-Dvisnet_rr_threshold=0.1 "
    cmd += "-Dvisnet_threshold=0.4 "
    cmd += "-Dblock_size={} ".format(block_size)
    cmd += "-Dtimeout={} ".format(300)
    # run_cmd(cmd, name)

# ===============================================================
# exit()
# start 
# slab x-0.5
# obj x-0.5
# light angle30

# seq 1 f30
# slab x-0.5~0

# seq 2 f30
# obj x-0.5~0

# seq 3 f30
# light angle 30~0

# seq 4 f30
# light angle 0~-30
# slab z0~-0.5
# obj x 0~0.5

# variables:
slab_x = -1
slab_z = 0
light_angle = 30
obj_x = -1

total_frames = 120

def run_cmd(command, name):
    print("Render {} ..".format(name))
    result = run(command, stdout=PIPE, stderr=PIPE, universal_newlines=True, shell=True)
    log_str = result.stdout
    with open('results/animations/misc_obj/log/{}_log.txt'.format(name), 'w') as file:
        file.write(log_str)

class AnimationState:
    def __init__(self, slab_x=None, slab_z=None, light_angle=None, obj_x=None):
        self.slab_x = slab_x
        self.slab_z = slab_z
        self.light_angle = light_angle
        self.obj_x = obj_x

    def __str__(self):
        return "AnimationState(slab_x={}, slab_z={}, light_angle={}, obj_x={})".format(self.slab_x, self.slab_z, self.light_angle, self.obj_x)
    
    @staticmethod
    def __interpolate(start, end, num_steps):
        if start is None:
            ValueError("Start value cannot be None for interpolation.")
        if end is None:
            return [start] * num_steps
        return [start + (end - start) * i / (num_steps - 1) for i in range(num_steps)]

    def sequence(self, end_state, num_frames):
        slab_x_values = self.__interpolate(self.slab_x, end_state.slab_x, num_frames)
        slab_z_values = self.__interpolate(self.slab_z, end_state.slab_z, num_frames)
        light_angle_values = self.__interpolate(self.light_angle, end_state.light_angle, num_frames)
        obj_x_values = self.__interpolate(self.obj_x, end_state.obj_x, num_frames)

        return [AnimationState(slab_x_values[i], slab_z_values[i], light_angle_values[i], obj_x_values[i]) for i in range(num_frames)]

class Transition:
    def __init__(self, end_state, num_frames):
        self.end_state = end_state
        self.num_frames = num_frames

    def render_transition(self, start_state, start_frame, enable_frames = None):
        sequence = start_state.sequence(self.end_state, self.num_frames)
        for i, state in enumerate(sequence):
            frame_number = start_frame + i
            if enable_frames is None or frame_number in enable_frames:
                print("Rendering frame {}: {}".format(frame_number, state))
                Transition.render(frame_number, state.slab_x, state.slab_z, state.light_angle, state.obj_x)
        return sequence[-1], start_frame + self.num_frames


    @staticmethod
    # def render(frames, slab_x, slab_z, light_angle, obj_x):
    #     Y = 0.3
    #     name = "slab_sms_animation_frames_{}".format(frames)
    #     cmd = "mitsuba "
    #     cmd += "slab_objocclude_visnet_sms.xml "
    #     cmd += "-o results/animations/misc_obj/allmoving/sms/{}.exr ".format(name)
    #     cmd += "-Dspp=1 "
    #     cmd += "-Dres=256 "
    #     cmd += "-Dslab_offset_x={} ".format(slab_x)
    #     cmd += "-Dslab_offset_z={} ".format(slab_z)
    #     cmd += "-Dlight_angle={} ".format(light_angle)
    #     cmd += "-Dmiscobj_angle={} ".format(-45)
    #     cmd += "-Dmiscobj_x={} ".format(obj_x)
    #     cmd += "-Dmiscobj_y={} ".format(0.3)
    #     cmd += "-Dsamples_per_pass=1 "
    #     cmd += "-Dcaustics_biased=false "
    #     cmd += "-Dvisnet_enable=false "
    #     cmd += "-Dblock_size={} ".format(block_size)
    #     cmd += "-Dtimeout={} ".format(timeout)
    #     run_cmd(cmd, name)
    def render(frames, slab_x, slab_z, light_angle, obj_x):
        Y = 0.3
        name = "slab_visnet_sms_animation_frames_{}".format(frames)
        cmd = "mitsuba "
        cmd += "slab_objocclude_visnet_sms.xml "
        export_path = "results/animations/misc_obj/allmoving/visnet/{}.exr".format(name)
        if os.path.exists(export_path):
            print("Frame {} already exists at {}. Skipping render.".format(frames, export_path))
            return
        cmd += "-o {} ".format(export_path)
        cmd += "-Dspp=100 "
        cmd += "-Dres=1024 "
        cmd += "-Dslab_offset_x={} ".format(slab_x)
        cmd += "-Dslab_offset_z={} ".format(slab_z)
        cmd += "-Dlight_angle={} ".format(light_angle)
        cmd += "-Dmiscobj_angle={} ".format(-45)
        cmd += "-Dmiscobj_x={} ".format(obj_x)
        cmd += "-Dmiscobj_y={} ".format(0.3)
        cmd += "-Dsamples_per_pass=1 "
        cmd += "-Dcaustics_biased=false "
        cmd += "-Dvisnet_enable=true "
        cmd += "-Dmodel_device=gpu "
        cmd += "-Dvisnet_rr_threshold=0.1 "
        cmd += "-Dvisnet_threshold=0.4 "
        cmd += "-Dblock_size={} ".format(block_size)
        cmd += "-Dtimeout={} ".format(timeout)
        run_cmd(cmd, name)
    # def render(frames, slab_x, slab_z, light_angle, obj_x):
    #         Y = 0.3
    #         name = "slab_sms_animation_snapshot_frames_{}".format(frames)
    #         cmd = "mitsuba "
    #         cmd += "slab_objocclude_visnet_sms.xml "
    #         cmd += "-o results/animations/misc_obj/allmoving/snapshot/{}.exr ".format(name)
    #         cmd += "-Dspp=100 "
    #         cmd += "-Dres=1024 "
    #         cmd += "-Dslab_offset_x={} ".format(slab_x)
    #         cmd += "-Dslab_offset_z={} ".format(slab_z)
    #         cmd += "-Dlight_angle={} ".format(light_angle)
    #         cmd += "-Dmiscobj_angle={} ".format(-45)
    #         cmd += "-Dmiscobj_x={} ".format(obj_x)
    #         cmd += "-Dmiscobj_y={} ".format(0.3)
    #         cmd += "-Dsamples_per_pass=1 "
    #         cmd += "-Dcaustics_biased=false "
    #         cmd += "-Dvisnet_enable=false "
    #         cmd += "-Dblock_size={} ".format(block_size)
    #         cmd += "-Dtimeout={} ".format(timeout)
    #         run_cmd(cmd, name)
    # def render(frames, slab_x, slab_z, light_angle, obj_x):
    #     Y = 0.3
    #     name = "slab_visnet_sms_animation_snapshot_frames_{}".format(frames)
    #     cmd = "mitsuba "
    #     cmd += "slab_objocclude_visnet_sms.xml "
    #     cmd += "-o results/animations/misc_obj/allmoving/snapshot/{}.exr ".format(name)
    #     cmd += "-Dspp=100 "
    #     cmd += "-Dres=1024 "
    #     cmd += "-Dslab_offset_x={} ".format(slab_x)
    #     cmd += "-Dslab_offset_z={} ".format(slab_z)
    #     cmd += "-Dlight_angle={} ".format(light_angle)
    #     cmd += "-Dmiscobj_angle={} ".format(-45)
    #     cmd += "-Dmiscobj_x={} ".format(obj_x)
    #     cmd += "-Dmiscobj_y={} ".format(0.3)
    #     cmd += "-Dsamples_per_pass=1 "
    #     cmd += "-Dcaustics_biased=false "
    #     cmd += "-Dvisnet_enable=true "
    #     cmd += "-Dmodel_device=gpu "
    #     cmd += "-Dvisnet_rr_threshold=0.1 "
    #     cmd += "-Dvisnet_threshold=0.4 "
    #     cmd += "-Dblock_size={} ".format(block_size)
    #     cmd += "-Dtimeout={} ".format(timeout)
    #     run_cmd(cmd, name)

class Animation:
    def __init__(self, initial_state):
        self.current_state = initial_state
        self.current_frame = 0
        self.transitions = []

    def add_transition(self, end_state, num_frames):
        transition = Transition(end_state, num_frames)
        self.transitions.append(transition)

    def render(self, enable_frames =None):
        for transition in self.transitions:
            self.current_state, self.current_frame = transition.render_transition(self.current_state, self.current_frame, enable_frames)


import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time() 
        result = func(*args, **kwargs)  
        end_time = time.time()  
        elapsed_time = end_time - start_time  
        print(f"Function '{func.__name__}' executed in {elapsed_time:.4f} seconds")
        return result  
    return wrapper
animation = Animation(AnimationState(slab_x, slab_z, light_angle, obj_x))
# animation.add_transition(AnimationState(slab_x=0), 30)
# animation.add_transition(AnimationState(obj_x=0), 30)
# animation.add_transition(AnimationState(light_angle=0), 30)
# animation.add_transition(AnimationState(light_angle=-30, obj_x=-1, slab_z=-0.5), 30)
animation.add_transition(AnimationState(slab_x=0), 40)
animation.add_transition(AnimationState(obj_x=0), 40)
animation.add_transition(AnimationState(light_angle=0), 40)
animation.add_transition(AnimationState(light_angle=-30, obj_x=-1, slab_z=-0.5), 40)

@timer
def run_animation():
    enable_frames = None
    # enable_frames = [0, 30, 60, 80, 119]

    animation.render(enable_frames=enable_frames)

run_animation()
