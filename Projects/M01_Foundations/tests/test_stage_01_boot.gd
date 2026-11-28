## Stage 1: Boot. Spec: stages/stage_01.md
extends "res://tests/course_test.gd"

const MAIN_SCENE := "res://scenes/main.tscn"


func test_main_scene_file_exists() -> void:
	assert_true(ResourceLoader.exists(MAIN_SCENE),
		"Save your main scene as res://scenes/main.tscn (Scene > Save Scene As..., into the 'scenes' folder, name it main.tscn).")


func test_main_scene_is_set_in_project_settings() -> void:
	assert_eq(main_scene_path(), MAIN_SCENE,
		"Set it as the Main Scene: Project > Project Settings > Application > Run > Main Scene. (Or press F5 and choose 'Select Current'.)")


func test_root_node_is_a_node2d_named_main() -> void:
	if not ResourceLoader.exists(MAIN_SCENE):
		fail_test("Create res://scenes/main.tscn first.")
		return
	var main: Node = add_child_autofree(load(MAIN_SCENE).instantiate())
	assert_is(main, Node2D, "The root node of main.tscn must be a Node2D. (Right-click the root > Change Type...)")
	assert_eq(main.name, &"Main", "Rename the root node to exactly: Main")


func test_title_label_shows_game_name() -> void:
	if not ResourceLoader.exists(MAIN_SCENE):
		fail_test("Create res://scenes/main.tscn first.")
		return
	var main: Node = add_child_autofree(load(MAIN_SCENE).instantiate())
	var title := main.get_node_or_null("Title")
	assert_not_null(title, "Add a Label as a direct child of Main, named exactly: Title")
	if title == null:
		return
	assert_is(title, Label, "The node named Title must be a Label.")
	assert_eq(title.text, "Harvest Rush", "Set the Title label's Text property to exactly: Harvest Rush")
