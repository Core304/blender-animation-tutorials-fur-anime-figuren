# Blender 5.x: was sich in Python geaendert hat

Kurzfassung der Punkte, die fuer Figuren, Animation und Effekte zaehlen. Quelle: blender-agent-skills (MIT), `api-changes-5x.md`; mit * selbst in 5.3.1 benutzt. Aeltere Tutorials scheitern meist genau hier.

| Alt | Neu |
|---|---|
| `action.fcurves` | Channelbag ueber `bpy_extras.anim_utils` (5.0) * |
| `material.use_nodes = True` | unnoetig, Material hat sofort Nodes (5.0) * |
| `blend_method`, `shadow_method` | `surface_render_method` = `DITHERED` / `BLENDED`; Schatten ueber `object.visible_shadow` * |
| `scene.node_tree` | `scene.compositing_node_group` (5.0) *; ab 5.3 veraltet zugunsten von `scene.compositor_effects.new(name)` + `.node_group` |
| Engine `BLENDER_EEVEE_NEXT` | `BLENDER_EEVEE` (5.0) * |
| `mesh.use_auto_smooth` | `bpy.ops.object.shade_smooth_by_angle` |
| `modifier["Socket_2"] = x` | `getattr(mod.properties.inputs, socket.identifier).value = x` (5.2) |
| `armature.layers` | Bone Collections: `arm.collections.new()` |
| `bone.select` | `pose_bone.select` (5.0) |
| `ng.inputs.new()` | `ng.interface.new_socket(name, in_out=, socket_type=)` * |
| Boolean `FAST` | `FLOAT`; dazu `EXACT`, `MANIFOLD` |
| Video ausgeben | zuerst `image_settings.media_type`, dann `file_format` |
| `bpy.data.grease_pencils_v3` | `bpy.data.grease_pencils` (5.0) * |
| LoopTools-Add-on | eingebaut (5.3): `mesh.relax_edge_loops`, `mesh.space_edge_loops_evenly` |
| Weight Paint | Auto Normalize ist ab 5.3 an |
| Sky `sun_disc` | beleuchtet ab 5.3 die Szene; mit eigener Sonne ausschalten |

Fehlt etwas: `dir(obj)` oder `T.bl_rna.properties.keys()` in der laufenden Version zeigen die Wahrheit schneller als jede Doku.
