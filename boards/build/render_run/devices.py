"""Run inside factory-startup Blender to select a usable Cycles backend."""
import sys

import bpy


def select(requested):
    if requested == "CPU":
        return "CPU", "explicit CPU render"
    preferences = bpy.context.preferences.addons["cycles"].preferences
    available = {item[0] for item in preferences.get_device_types(bpy.context)}
    choices = ("OPTIX", "CUDA", "HIP", "ONEAPI", "METAL") if requested == "AUTO" else (requested,)
    for backend in choices:
        if backend in available:
            names = [device.name for device in preferences.get_devices_for_type(backend)
                     if device.type == backend and getattr(device, "meets_driver_requirement", True)]
            if names:
                return backend, ", ".join(names)
    raise RuntimeError(f"No supported Cycles GPU for {requested}. Check GPU drivers or explicitly use --device CPU.")


if __name__ == "__main__":
    print("OOMP_DEVICE", *select(sys.argv[-1]), flush=True)
