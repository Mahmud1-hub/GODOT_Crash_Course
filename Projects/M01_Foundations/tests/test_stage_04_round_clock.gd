## Stage 4: Round clock. Spec: stages/stage_04.md
extends "res://tests/course_test.gd"

const PATH := "res://scripts/round_clock.gd"
const HINT := "Create scripts/round_clock.gd with 'class_name RoundClock' and 'extends RefCounted'."

var clock_script: GDScript
var clock: Object


func before_each() -> void:
	clock_script = load_script_or_fail(PATH, HINT)
	clock = clock_script.new() if clock_script != null else null


func _ready_for_test() -> bool:
	if clock == null:
		return false
	return (require_property(clock, "remaining", "var remaining: float = 0.0")
		and require_method(clock_script, "start", "func start(seconds: float) -> void")
		and require_method(clock_script, "tick", "func tick(delta: float) -> void")
		and require_method(clock_script, "is_over", "func is_over() -> bool"))


func test_class_name() -> void:
	if clock_script == null:
		return
	assert_eq(clock_script.get_global_name(), &"RoundClock", "Add: class_name RoundClock")


func test_start_sets_remaining() -> void:
	if not _ready_for_test():
		return
	clock.start(60.0)
	assert_almost_eq(clock.remaining, 60.0, 0.001, "start(60) sets remaining to 60")
	assert_false(clock.is_over(), "A freshly started clock is not over")


func test_tick_counts_down() -> void:
	if not _ready_for_test():
		return
	clock.start(10.0)
	clock.tick(0.5)
	clock.tick(2.0)
	assert_almost_eq(clock.remaining, 7.5, 0.001, "10 - 0.5 - 2.0 = 7.5")


func test_never_below_zero_and_over() -> void:
	if not _ready_for_test():
		return
	clock.start(1.0)
	clock.tick(5.0)
	assert_almost_eq(clock.remaining, 0.0, 0.001, "remaining stops at 0, never negative (use maxf())")
	assert_true(clock.is_over(), "When remaining reaches 0 the round is over")


func test_new_clock_is_over() -> void:
	if not _ready_for_test():
		return
	assert_true(clock.is_over(), "A clock that was never started has 0 remaining, so is_over() is true")


func test_format_time() -> void:
	if not require_method(clock_script, "format_time", "static func format_time(seconds: float) -> String"):
		return
	assert_eq(clock_script.format_time(65.0), "01:05", "65 seconds -> \"01:05\"")
	assert_eq(clock_script.format_time(0.0), "00:00", "0 -> \"00:00\"")
	assert_eq(clock_script.format_time(9.0), "00:09", "Pad with zeros: 9 -> \"00:09\" (hint: \"%02d\")")
	assert_eq(clock_script.format_time(59.2), "01:00", "Countdowns round UP: 59.2 -> \"01:00\" (hint: ceili())")
	assert_eq(clock_script.format_time(600.0), "10:00", "600 -> \"10:00\"")
	assert_eq(clock_script.format_time(-3.0), "00:00", "Negative time shows \"00:00\"")
