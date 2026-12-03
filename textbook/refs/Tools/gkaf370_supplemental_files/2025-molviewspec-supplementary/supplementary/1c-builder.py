import molviewspec as mvs

server_response = {
    "planePoint1": [27.6286077232155, 10.3137003539375, 17.3841276600337],
    "planePoint2": [24.2923627786858, 13.70617189513, -17.3918785297573],
    "normalVector": [0.0950497135193607, -0.096651610860181, 0.99076940711652],
    "centroid": [25.9604852509506, 12.0099361245337, -0.00387543486177577],
    "radius": 29.8063842867283,
}

normal = _normalize(server_response["normalVector"])
reference = [1, 0, 0] if abs(_dot(normal, [1, 0, 0])) < 0.9 else [0, 1, 0]
major_axis = _normalize(_cross(normal, reference))
minor_axis = _normalize(_cross(normal, major_axis))

builder = mvs.create_builder()
(
    builder.download(url="https://files.wwpdb.org/download/3sn6.cif")
    .parse(format="mmcif")
    .assembly_structure(assembly_id="1")
    .component()
    .representation(type="cartoon")
    # must provide an arbitrary color to set custom properties
    .color(color="white", custom={"molstar_use_default_coloring": True})
)
(
    builder.primitives(tooltip="Membrane Layer", opacity=0.66)
    .ellipse(
        center=server_response["planePoint1"],
        major_axis=major_axis,
        minor_axis=minor_axis,
        radius_major=server_response["radius"],
        as_circle=True,
        tooltip="Inner Membrane",
    )
    .ellipse(
        center=server_response["planePoint2"],
        major_axis=major_axis,
        minor_axis=minor_axis,
        radius_major=server_response["radius"],
        as_circle=True,
        tooltip="Outer Membrane",
    )
)

builder.save_state(destination='1c.mvsj', indent=2)


def _normalize(v):
    length = (v[0] ** 2 + v[1] ** 2 + v[2] ** 2) ** 0.5
    return [v[0] / length, v[1] / length, v[2] / length] if length != 0 else v

def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]