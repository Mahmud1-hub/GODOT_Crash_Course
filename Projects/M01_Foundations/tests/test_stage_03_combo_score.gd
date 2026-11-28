## Stage 3: Combo score. Spec: stages/stage_03.md
extends "res://tests/course_test.gd"

const PATH := "res://scripts/score.gd"
const HINT := "Create scripts/score.gd with 'class_name Score' and 'extends RefCounted'."

var score_script: GDScript
var score: Object


func before_each() -> void:
	score_script = load_script_or_fail(PATH, HINT)
	score = null
	if score_script != null:
		score = score_script.new()


func _ready_for_test() -> bool:
	if score == null:
		return false
	return (require_property(score, "total", "var total: int = 0")
		and require_property(score, "combo", "var combo: int = 0")
		and require_method(score_script, "collect", "func collect(points: int) -> int")
		and require_method(score_script, "multiplier", "func multiplier() -> int")
		and require_method(score_script, "break_combo", "func break_combo() -> void"))


func test_class_name_and_base() -> void:
	if score_script == null:
		return
	assert_eq(score_script.get_global_name(), &"Score", "Add: class_name Score")
	assert_is(score, RefCounted, "Score should 'extends RefCounted' (it's data, not a node).")


func test_starts_at_zero() -> void:
	if not _ready_for_test():
		return
	assert_eq(score.total, 0, "A new Score starts with total = 0")
	assert_eq(score.combo, 0, "A new Score starts with combo = 0")
	assert_eq(score.multiplier(), 1, "With combo 0 the multiplier is 1")


func test_first_five_collects_are_x1() -> void:
	if not _ready_for_test():
		return
	for i in 5:
		assert_eq(score.collect(10), 10, "Collect #%d: multiplier is still x1, so 10 points earned" % (i + 1))
	assert_eq(score.total, 50, "5 collects of 10 = 50 total")
	assert_eq(score.combo, 5, "combo goes up by 1 on every collect")


func test_sixth_collect_is_x2() -> void:
	if not _ready_for_test():
		return
	for i in 5:
		score.collect(10)
	assert_eq(score.multiplier(), 2, "combo 5 -> multiplier = 1 + 5 / 5 = 2")
	assert_eq(score.collect(10), 20, "The 6th collect uses the multiplier BEFORE combo increases: 10 x 2 = 20")
	assert_eq(score.total, 70, "50 + 20 = 70")


func test_multiplier_caps_at_three() -> void:
	if not _ready_for_test():
		return
	for i in 10:
		score.collect(1)
	assert_eq(score.multiplier(), 3, "combo 10 -> 1 + 10 / 5 = 3")
	for i in 20:
		score.collect(1)
	assert_eq(score.multiplier(), 3, "The multiplier never goes above 3 (use mini() or an if).")


func test_break_combo_resets_combo_not_total() -> void:
	if not _ready_for_test():
		return
	for i in 7:
		score.collect(10)
	var total_before: int = score.total
	score.break_combo()
	assert_eq(score.combo, 0, "break_combo() sets combo back to 0")
	assert_eq(score.total, total_before, "break_combo() must NOT change total")
	assert_eq(score.multiplier(), 1, "After a break the multiplier is x1 again")


func test_negative_points_are_ignored() -> void:
	if not _ready_for_test():
		return
	assert_eq(score.collect(-50), 0, "collect() with negative points earns 0 (defensive code!)")
	assert_eq(score.total, 0, "Negative points must not reduce the total")
	assert_eq(score.combo, 0, "A rejected collect doesn't count toward the combo")
