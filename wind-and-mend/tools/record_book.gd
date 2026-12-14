extends "res://tests/play_through.gd"
## Marketing recorder: one full job of a look new to the book, then open the collection book.
var rec_item := "music_box/cherry"
var rec_seed := 31

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() > 0 and args[0] != "":
		rec_item = args[0]
	if args.size() > 1:
		rec_seed = int(args[1])
	bench = load("res://game/bench.tscn").instantiate()
	bench.force_item = rec_item
	bench.save_path = "user://rec_book.json"
	bench.tips_on = false
	bench.job = 100
	DirAccess.remove_absolute(bench.save_path)
	root.add_child(bench)
	DisplayServer.window_set_flag(DisplayServer.WINDOW_FLAG_MOUSE_PASSTHROUGH, true)
	run.call_deferred()

func run() -> void:
	await settle()
	bench.book = {"alarm_clock/classic": 4, "alarm_clock/ruby": 1, "alarm_clock/sailor": 1, "alarm_clock/rainbow": 2, "music_box/rosewood": 2, "music_box/tin": 1}
	bench.start_job(rec_seed)
	await settle()
	print("REC item ", rec_item, " seed ", rec_seed, " faults ", bench.state.faults, " t=", Time.get_ticks_msec())
	await wait(30)
	await full_job(rec_seed, "rec")
	print("REC done fixed=", bench.state.is_fixed(), " finished=", bench.finished, " t=", Time.get_ticks_msec())
	await wait(200)
	print("REC book t=", Time.get_ticks_msec())
	await tap(bench._book_rect())
	await wait(180)
	var bp = bench.book_panel
	print("REC tab t=", Time.get_ticks_msec(), " pages=", bp.pages())
	await tap(bp.tab_rect(0))
	await wait(150)
	if bp.pages() > 1:
		await tap(bp.next_rect())
		await wait(120)
	await tap(bp.tab_rect(1))
	await wait(120)
	await tap(bp.close_rect())
	await wait(60)
	print("REC end t=", Time.get_ticks_msec())
	quit()
