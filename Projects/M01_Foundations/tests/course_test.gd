## Shared helpers for stage tests. You don't need to edit this file.
## The helpers check that files and functions exist BEFORE using them, so a
## missing piece gives you a clear hint instead of a crash.
extends GutTest


## Loads a script if it exists; otherwise fails the test with a hint.
func load_script_or_fail(path: String, hint: String) -> GDScript:
	if not ResourceLoader.exists(path):
		fail_test("Missing file '%s'. %s" % [path, hint])
		return null
	var script := load(path) as GDScript
	if script == null:
		fail_test("'%s' exists but isn't a GDScript file." % path)
	elif not script.can_instantiate():
		fail_test("'%s' has an error and can't be used. Open it in Godot and fix the red errors first." % path)
		return null
	return script


## True if the script itself declares a function with this name.
func script_has_method(script: GDScript, method_name: String) -> bool:
	for m in script.get_script_method_list():
		if m.name == method_name:
			return true
	return false


## Fails the test (with a hint) if the script doesn't declare the function.
func require_method(script: GDScript, method_name: String, signature: String) -> bool:
	if script == null:
		return false
	if not script_has_method(script, method_name):
		fail_test("Function missing: %s  (check the spelling and that it's in the right file)" % signature)
		return false
	return true


## Fails the test if an object doesn't have a property.
func require_property(obj: Object, prop: String, declaration: String) -> bool:
	if not prop in obj:
		fail_test("Variable missing: %s" % declaration)
		return false
	return true


## Resolves the project's main scene path, handling Godot's "uid://" format.
func main_scene_path() -> String:
	var value: String = ProjectSettings.get_setting("application/run/main_scene", "")
	if value.begins_with("uid://"):
		var id := ResourceUID.text_to_id(value)
		if ResourceUID.has_id(id):
			return ResourceUID.get_id_path(id)
	return value
