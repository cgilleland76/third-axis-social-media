extends "res://tests/play_through.gd"
## Shows several looks as they arrive on the bench (aged, unrepaired), ~3 s each.
func _initialize() -> void:
	bench = load("res://game/bench.tscn").instantiate()
	bench.force_item = "alarm_clock/walnut"
	bench.save_path = "user://rec_lineup.json"
	bench.tips_on = false
	bench.job = 100
	DirAccess.remove_absolute(bench.save_path)
	root.add_child(bench)
	DisplayServer.window_set_flag(DisplayServer.WINDOW_FLAG_MOUSE_PASSTHROUGH, true)
	run.call_deferred()

func run() -> void:
	await settle()
	var items := OS.get_cmdline_user_args()
	var i := 0
	for it in items:
		bench.force_item = it
		bench.start_job(70 + i)
		i += 1
		await settle()
		print("REC look ", it, " t=", Time.get_ticks_msec())
		await wait(100)
	quit()
