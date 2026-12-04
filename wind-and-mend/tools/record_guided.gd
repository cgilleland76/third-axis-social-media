extends "res://tests/play_through.gd"
## Wind & Mend marketing recorder: a brand-new player's FIRST job, as the game guides it:
## welcome card, Hand card, then each step lit up by the hint glow, each tool's card the first time.
##   xvfb-run ... --script res://tests/record_guided.gd -- <seed>

var rec_seed := 500


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() > 0 and args[0] != "":
		rec_seed = int(args[0])
	bench = load("res://game/bench.tscn").instantiate()
	bench.save_path = "user://rec_guided.json"
	DirAccess.remove_absolute(bench.save_path)
	root.add_child(bench)
	DisplayServer.window_set_flag(DisplayServer.WINDOW_FLAG_MOUSE_PASSTHROUGH, true)
	run.call_deferred()


func run() -> void:
	bench.tips_on = true
	bench._tips_seen.clear()
	bench.job = 0
	var anywhere := Rect2(Vector2(bench._screen.x * 0.5, bench._screen.y * 0.45), Vector2(4, 4))
	await settle()
	bench.start_job(rec_seed)
	await settle()
	print("REC guided item ", bench.device.item(), " faults ", bench.state.faults, " t=", Time.get_ticks_msec())
	await wait(150)                       # read the welcome card
	await tap(anywhere)
	await wait(120)                       # read the hand card
	await tap(anywhere)
	var steps := 0
	var last := {}
	while not bench.finished and steps < 80:
		steps += 1
		await wait(50)                    # let the glow and the words show
		var h: Dictionary = bench._hint
		if h.is_empty() or h == last:
			print("REC stuck at step ", steps)
			break
		last = h
		print("REC step ", steps, " ", h["do"], " ", h["text"])
		match h["do"]:
			"flip":
				await tap(bench._flip_rect())
			"lever":
				var t: Rect2 = bench.beat.track()
				button(t.get_center(), true)
				motion(Vector2(t.position.x + (bench.beat.target + 1) * 0.5 * t.size.x, t.get_center().y))
				await create_timer(2.5).timeout
				button(t.get_center(), false)
			"next":
				break
			_:
				await follow_slow(h)
	print("REC done finished=", bench.finished, " steps=", steps)
	await wait(150)
	quit()


## Like follow(), but leaves a tool's how-to card up long enough to read.
func follow_slow(h: Dictionary) -> void:
	var want: int = bench.TOOL_ART.find(h["tool"])
	if want != bench.tool:
		await pick_tool(want)
		if bench.tip.visible:
			await wait(110)
			await tap(Rect2(Vector2(bench._screen.x * 0.5, bench._screen.y * 0.45), Vector2(4, 4)))
			await wait(10)
	await follow(h)
