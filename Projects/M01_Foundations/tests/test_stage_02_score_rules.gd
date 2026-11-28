## Stage 2: Score rules. Spec: stages/stage_02.md
extends "res://tests/course_test.gd"

const PATH := "res://scripts/score_rules.gd"
const HINT := "Create it: FileSystem dock > right-click 'scripts' > New Script... > name it score_rules.gd"

var rules: GDScript


func before_each() -> void:
	rules = load_script_or_fail(PATH, HINT)


func test_has_class_name_score_rules() -> void:
	if rules == null:
		return
	assert_eq(rules.get_global_name(), &"ScoreRules", "Put this line at the top of the script: class_name ScoreRules")


func test_crop_points_for_each_crop() -> void:
	if not require_method(rules, "crop_points", "static func crop_points(crop_type: String) -> int"):
		return
	assert_eq(rules.crop_points("carrot"), 10, "crop_points(\"carrot\") should return 10")
	assert_eq(rules.crop_points("pumpkin"), 25, "crop_points(\"pumpkin\") should return 25")
	assert_eq(rules.crop_points("golden"), 100, "crop_points(\"golden\") should return 100")


func test_unknown_crop_is_worth_zero() -> void:
	if not require_method(rules, "crop_points", "static func crop_points(crop_type: String) -> int"):
		return
	assert_eq(rules.crop_points("rock"), 0, "Unknown crops are worth 0 points.")
	assert_eq(rules.crop_points(""), 0, "An empty name is an unknown crop: 0 points.")
	assert_eq(rules.crop_points("Carrot"), 0, "Names are case-sensitive: \"Carrot\" is not \"carrot\", so 0 points.")


func test_is_valid_crop() -> void:
	if not require_method(rules, "is_valid_crop", "static func is_valid_crop(crop_type: String) -> bool"):
		return
	assert_true(rules.is_valid_crop("carrot"), "is_valid_crop(\"carrot\") should be true")
	assert_true(rules.is_valid_crop("golden"), "is_valid_crop(\"golden\") should be true")
	assert_false(rules.is_valid_crop("rock"), "is_valid_crop(\"rock\") should be false")


func test_all_crop_types_lists_the_three_crops() -> void:
	if not require_method(rules, "all_crop_types", "static func all_crop_types() -> Array[String]"):
		return
	var types: Array = rules.all_crop_types()
	assert_eq(types.size(), 3, "all_crop_types() should return exactly 3 names.")
	for t in ["carrot", "pumpkin", "golden"]:
		assert_has(types, t, "all_crop_types() is missing \"%s\"" % t)
