extends "res://tests/play_through.gd"
## Wind & Mend marketing recorder: plays ONE whole job, start to finish, with no checks.
## Copy into the project's tests/ folder (a scratch copy, never the user's files), then:
##   xvfb-run -a -s "-screen 0 1400x1500x24" godot --path . --rendering-driver opengl3 \
##     --fixed-fps 30 --write-movie job.avi --script res://tests/record_job.gd -- <item> <seed>
## item = "device/variant" from Content.all() (default alarm_clock/classic); seed default 21.

var rec_item := "alarm_clock/classic"
var rec_seed := 21
var rec_story := ""


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() > 0 and args[0] != "":
		rec_item = args[0]
	if args.size() > 1:
		rec_seed = int(args[1])
	if args.size() > 2:
		rec_story = args[2]
	bench = load("res://game/bench.tscn").instantiate()
	bench.force_item = rec_item
	bench.force_story = rec_story
	bench.save_path = "user://rec_save.json"      # never the player's own save
	bench.tips_on = false     # no how-to cards (build of 2026-12-03 added them)
	bench.job = 100           # full-size job; the first jobs are now small learning jobs
	DirAccess.remove_absolute(bench.save_path)
	root.add_child(bench)
	DisplayServer.window_set_flag(DisplayServer.WINDOW_FLAG_MOUSE_PASSTHROUGH, true)
	run.call_deferred()


func run() -> void:
	await settle()
	bench.start_job(rec_seed)
	await settle()
	print("REC item ", rec_item, " seed ", rec_seed, " faults ", bench.state.faults)
	await wait(30)
	# Read the ticket clue.
	button(Vector2(200, 100), true)
	button(Vector2(200, 100), false)
	await wait(75)
	# Loupe over the first fault.
	var keys: Array = bench.state.faults.keys()
	if keys.size() > 0:
		await go_to(keys[0])
		await pick_tool(4)   # Inspect (was Loupe)
		var p := at(keys[0])
		button(p, true)
		for i in 40:
			motion(p + Vector2(cos(i * 0.3), sin(i * 0.3)) * 18.0)
			await wait(2)
		button(p, false)
		await wait(45)
	print("REC strip t=", Time.get_ticks_msec())
	await full_job(rec_seed, "rec")
	print("REC done fixed=", bench.state.is_fixed(), " finished=", bench.finished, " fails=", bad)
	await wait(120)
	quit()
