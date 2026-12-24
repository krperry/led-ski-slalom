"""Keys, sounds and words of LED Ski Slalom."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

import main
from game import (FALLEN, GATE, LANES, LIVE, OVER, READY, ROUGH, TREE, Rules,
                  Thing)


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start(Rules(), seed=1)
    return app


def press(app, *keys):
    for key in keys:
        app.key(key)
        app.key_up(key)


def go(app, *things, speed=20.0, lane=2):
    """Start, with only these things on the slope."""
    course = app.game.course
    course.gates = [t for t in things if t.kind == GATE]
    course.hazards = [t for t in things if t.kind != GATE]
    course.end = 10 ** 9
    if course.finish:
        course.finish = 1000
    press(app, pygame.K_SPACE)
    app.game.speed, app.game.lane = speed, lane
    app.played.clear()


def test_a_run_by_keyboard(app):
    assert "Press Space to start" in app.spoken[-1]
    go(app, speed=0.0)
    assert app.game.state == LIVE
    run_for(app, 3)
    glide = app.game.speed
    app.key(pygame.K_UP)
    press(app, pygame.K_RIGHT)           # Up is still held
    assert app.game.lane == 3 and heard(app, "lane") == [("skis", "lane", 3)]
    run_for(app, 1)
    assert app.game.lane == 3 and app.game.speed > glide
    app.key_up(pygame.K_UP)
    app.key(pygame.K_DOWN)
    run_for(app, 3)
    assert app.game.speed == 8


def test_the_newest_arrow_counts_and_a_held_one_goes_on(app):
    go(app)
    app.key(pygame.K_LEFT)
    app.key(pygame.K_RIGHT)
    run_for(app, 2)
    assert app.game.lane == LANES - 1
    app.key_up(pygame.K_RIGHT)
    run_for(app, 2)
    assert app.game.lane == 0


def test_stopping_lets_go_of_the_keys(app):
    go(app, speed=28.0)
    app.key(pygame.K_UP)
    app.key(pygame.K_RIGHT)
    app.handle(pygame.event.Event(pygame.WINDOWFOCUSLOST))
    assert app.page == "Game menu"
    lane, time = app.game.lane, app.game.time
    run_for(app, 2)
    assert app.game.time == time
    app.key(pygame.K_ESCAPE)
    run_for(app, 5)
    assert app.game.lane == lane and app.game.speed == 28
    assert heard(app, "wind")[-1][2] == 5         # the wind is back


def test_asking_never_changes_the_game(app):
    go(app, Thing(TREE, 1, 5), Thing(GATE, 4, 8), Thing(GATE, 2, 11),
       Thing(ROUGH, 0, 14))
    g = app.game
    g.tally.passed, g.penalty, g.time = 4, 3, 61.2
    app.game.course.gates[:0] = [Thing(GATE, 0, -1)] * 4
    for key, words in (
            (pygame.K_s, "4 of 25 gates passed, 0 missed. 1 minute 4.2 "
                         "seconds, 3 of them added."),
            (pygame.K_l, "Lane 3."), (pygame.K_v, "20 miles an hour."),
            (pygame.K_g, "Lane 3. Tree in lane 2, 1 to your left, in 5 "
                         "squares. Gate in lane 5, 2 to your right, in 8 "
                         "squares. Gate in lane 3, straight ahead, in 11 "
                         "squares."),
            (pygame.K_k, "4 gates passed, 0 missed. Best row: 0.")):
        before = app.board_view(), g.ticks
        app.key(key)
        assert app.spoken[-1].startswith(words)
        assert (app.board_view(), g.ticks) == before
    app.key(pygame.K_g)
    assert "Rough" not in app.spoken[-1]          # not in the picture yet


# ---- looking at the course -----------------------------------------------
def test_the_course_can_be_looked_at_without_a_clock(app):
    press(app, pygame.K_p)
    assert app.page == main.LOOK
    assert app.spoken[-1].startswith("Look at the course. Up and Down")
    items, things = app.page_items(), app.game.course.everything()
    assert len(items) == len(things) + 1
    assert items[-1] == f"Finish: at {app.game.course.finish}"
    for n in range(1, len(items)):
        press(app, pygame.K_DOWN)
        assert app.spoken[-1] == items[n]
    app.draw()
    press(app, pygame.K_RETURN)          # hears it again
    run_for(app, 5)
    assert app.game.ticks == 0
    press(app, pygame.K_ESCAPE)
    assert app.page == "game" and app.game.state == READY
    assert "Press Space to start." in app.spoken[-1]
    press(app, pygame.K_SPACE)
    assert app.game.state == LIVE
    assert app.game.course.everything() == things      # nothing was hidden
    press(app, pygame.K_p)
    assert app.page == "game" and "only before" in app.spoken[-1]


def test_an_endless_course_cannot_be_looked_at(app):
    app.start(Rules(gates=0), seed=1)
    assert "P looks" not in app.spoken[-1]
    press(app, pygame.K_p)
    assert app.page == "game" and "no end" in app.spoken[-1]


def test_the_same_course_again_or_a_new_one(app):
    first = app.game.course.everything()
    press(app, pygame.K_SPACE, pygame.K_ESCAPE)
    app.choice = app.page_items().index("Ski this course again")
    press(app, pygame.K_RETURN)
    assert app.game.state == READY
    assert app.game.course.everything() == first
    press(app, pygame.K_SPACE, pygame.K_ESCAPE)
    app.choice = app.page_items().index("Ski a new course")
    press(app, pygame.K_RETURN)
    assert app.game.course.everything() != first


def test_a_numbered_course_is_the_same_for_everyone(tmp_path):
    courses = []
    for seed in (1, 2):
        app = make_app(tmp_path, seed=seed)
        app.welcoming = False
        app.chosen.update({"Course": "number 3", "Gates": "15",
                           "Snow": "icy"})
        app.actions()["Start the custom run"]()
        assert app.game.rules == Rules("standard", 15, "icy")
        courses.append(app.game.course.everything())
    assert courses[0] == courses[1]


# ---- sound tells what the picture tells ----------------------------------
def test_the_gate_says_its_lane_and_the_way_to_it(app):
    go(app, Thing(GATE, 3, 11))
    run_for(app, 1)
    assert {h[2:] for h in heard(app, "gate")} == {(3, 1)}
    app.played.clear()
    press(app, pygame.K_RIGHT)
    run_for(app, 0.2)
    assert {h[2:] for h in heard(app, "gate")} == {(3, 0)}
    app.played.clear()
    press(app, pygame.K_RIGHT)
    run_for(app, 0.3)
    assert heard(app, "gate")[-1][2:] == (3, -1)
    app.chosen["Direction in the gate sound"] = "off"
    app.played.clear()
    run_for(app, 1)
    assert {h[2:] for h in heard(app, "gate")} == {(3, None)}


def test_only_the_next_gate_sounds_and_only_in_the_picture(app):
    go(app, Thing(GATE, 1, 14), Thing(GATE, 4, 17))
    run_for(app, 0.6)
    assert not heard(app, "gate")
    run_for(app, 4)
    assert {h[2] for h in heard(app, "gate")} == {1}
    run_for(app, 3)
    assert heard(app, "missed") and heard(app, "gate")[-1][2] == 4


def test_nearer_things_are_heard_more_often(app):
    counts = []
    for at in (11, 6, 2):
        app.start(Rules(), seed=1)
        go(app, Thing(GATE, 1, at), Thing(TREE, 3, at))
        app.game.tick = lambda: None     # stand still
        run_for(app, 6)
        counts.append((len(heard(app, "gate")), len(heard(app, "tree"))))
    for kind in (0, 1):
        far, middle, near = (count[kind] for count in counts)
        assert far * 1.25 < middle and middle * 1.25 < near


def test_every_hazard_in_sight_is_heard_and_growls_in_your_lane(app):
    go(app, Thing(TREE, 0, 9), Thing(TREE, 2, 9), Thing(ROUGH, 4, 9),
       Thing(TREE, 1, 25))
    run_for(app, 2)
    assert {h[2:] for h in heard(app, "tree")} == {(0, False), (2, True)}
    assert {h[2:] for h in heard(app, "rough")} == {(4, False)}


def test_the_warning_comes_before_the_fall(app):
    go(app, Thing(TREE, 2, 7), speed=28.0)
    first = None
    for n in range(400):
        app.update(0.01)
        if first is None and heard(app, "warning"):
            first = n
        if app.game.state == FALLEN:
            break
    assert 70 <= n - first <= 95
    assert heard(app, "fall")
    run_for(app, 2.2)
    assert "You hit a tree." in app.spoken and heard(app, "up_again")


def test_the_wind_follows_the_speed(app):
    go(app, speed=0.0)
    app.key(pygame.K_UP)
    run_for(app, 15)
    steps = [e[2] for e in heard(app, "wind")]
    assert steps == list(range(steps[0], 12)) and steps[0] == 0


def test_wind_loops_without_a_seam_and_gets_higher():
    import numpy as np

    import sounds
    middles = []
    for step in range(0, 14):
        wave = sounds.wind(step)
        assert abs(wave[0] - wave[-1]) < 2.5 * np.abs(np.diff(wave)).max()
        strength = np.abs(np.fft.rfft(wave)) ** 2
        middles.append((strength * np.arange(len(strength))).sum()
                       / strength.sum())
    assert middles == sorted(middles)


def test_all_five_lanes_differ_in_mono(app):
    app.chosen["Speakers"] = "mono"
    assert {app.side(lane)[0] for lane in range(LANES)} == {0}
    for name, more in (("lane", [()]), ("gate", [(-1,), (0,), (1,),
                                                 (None,)]),
                       ("tree", [(False,), (True,)]),
                       ("rough", [(False,), (True,)])):
        made = {pygame.sndarray.array(app.sound(name, lane, *rest)).tobytes()
                for lane in range(LANES) for rest in more}
        assert len(made) == LANES * len(more), name


def test_notes_of_the_lanes_are_far_apart():
    from sounds import LANE_NOTES
    for low, high in zip(LANE_NOTES, LANE_NOTES[1:]):
        assert high / low > 1.45


def ski_by_ear(app, tuck=True):
    """Ski by the cues that ACCESSIBILITY.md describes, and no others.

    A skier who hears a sound and acts a sixth of a second later, at most
    five times a second.
    """
    press(app, pygame.K_SPACE)
    now, wait, lane = 0.0, 0.0, 2
    last, near = [-9.0] * LANES, [12.0] * LANES
    way, heard_at, far, alarm = 0, -9.0, 12.0, -9.0
    plan: list[tuple] = []               # what was decided, and when
    for _ in range(60000):
        if app.game.state == OVER:
            break
        app.update(0.01)
        now += 0.01
        new = app.played[:]
        app.played.clear()
        for _, name, *details in new:
            if name == "gate":
                far = max(0.0, (now - heard_at - 0.2) / 0.05)
                heard_at, way = now, details[1]
            elif name in ("tree", "rough"):
                n = details[0]
                gap = now - last[n]
                near[n] = max(0.0, (gap - 0.24) / 0.07) if gap < 1.3 else 11
                last[n] = now
            elif name == "lane":
                lane = details[0]
            elif name in ("passed", "missed"):
                way, far = 0, 12.0
            elif name == "warning":
                alarm = now
        while plan and plan[0][0] <= now:
            press(app, plan.pop(0)[1])
        wait -= 0.01
        if wait > 0:
            continue

        def shut(n, limit):
            return not 0 <= n < LANES or (
                now - last[n] < 1.2 and near[n] < limit)
        turn = 0
        if now - alarm < 0.15 or shut(lane, 3.5):    # something growls
            sides = [way, 1, -1] if way else [1, -1]
            turn = next((s for s in sides if not shut(lane + s, 5)), 0)
        elif way and not shut(lane + way, 3.5):
            turn = way
        fast = tuck and way == 0 and not turn
        (app.key if fast else app.key_up)(pygame.K_UP)
        slow = way != 0 and far < 4 or (shut(lane, 5) and not turn)
        (app.key if slow else app.key_up)(pygame.K_DOWN)
        if turn:
            plan.append((now + 0.16, pygame.K_RIGHT if turn > 0
                         else pygame.K_LEFT))
            wait = 0.34
        else:
            wait = 0.05
    return app.game


def ski_four(tmp_path, level, tuck, speakers="stereo"):
    """Four courses of 25 gates: passed, falls and the time of all."""
    passed, falls, time = 0, 0, 0.0
    for seed in range(4):
        app = make_app(tmp_path)
        app.welcoming = False
        app.chosen["Speakers"] = speakers
        app.draw = lambda: pytest.fail("no looking")
        app.start(Rules(level), seed=seed)
        game = ski_by_ear(app, tuck)
        assert game.why == "finish"
        passed += game.tally.passed
        falls += game.tally.falls
        time += game.total
    return passed, falls, time


@pytest.mark.parametrize("speakers", ["stereo", "mono"])
@pytest.mark.parametrize("level, most_falls", [("easy", 0), ("standard", 3)])
def test_courses_can_be_skied_by_ear_alone(tmp_path, level, most_falls,
                                           speakers):
    passed, falls, _ = ski_four(tmp_path, level, False, speakers)
    assert passed >= 98 and falls <= most_falls


def test_speed_is_a_risk_that_pays(tmp_path):
    """Going fast by ear is quicker, but the same skier falls more."""
    _, careful, slow = ski_four(tmp_path, "standard", False)
    passed, falls, fast = ski_four(tmp_path, "standard", True)
    assert fast < slow and falls > careful and passed >= 90


def test_sounds_and_speech_never_change_the_game(tmp_path):
    logs = []
    for choices in ({}, {"Speakers": "mono", "Announcements": "short",
                         "Direction in the gate sound": "off"},
                    {"Sounds for blind players": "off"}):
        app = make_app(tmp_path)
        app.chosen.update(choices)
        app.welcoming, log, dice = False, [], random.Random(5)
        app.start(Rules(gates=40), seed=9)
        press(app, pygame.K_SPACE)
        app.key(pygame.K_UP)
        for _ in range(300):
            press(app, dice.choice((pygame.K_LEFT, pygame.K_RIGHT,
                                    pygame.K_g, pygame.K_s)))
            run_for(app, 0.2)
            log.append(app.board_view())
        logs.append(log)
    assert logs[0] == logs[1] == logs[2]


# ---- words and pages -----------------------------------------------------
def finish(app, record, seconds, *things):
    app.start(Rules(), "", record, seed=4)
    go(app, *things)
    app.game.course.finish, app.game.time = 4, seconds - 2
    run_for(app, 4)
    assert app.game.state == OVER and heard(app, "finish")


def test_the_finish_and_the_best_time(app):
    finish(app, "trial", 62.0, Thing(GATE, 2, 2))
    assert app.spoken[-1].startswith("You finished in 1 minute ")
    assert app.spoken[-1].endswith(
        "1 of 25 gates. A clean run! A new best time! Press Enter for the "
        "menu, or R to ski the course again.")
    best = app.records["trial"]
    finish(app, "trial", 70.0)
    assert app.records["trial"] == best and "best time" not in app.spoken[-1]
    finish(app, "trial", 50.0, Thing(GATE, 0, 2))
    assert app.records["trial"] < best           # less is better
    assert "with 3 seconds added for missed gates" in app.spoken[-1]
    app.draw()
    seed = app.game.seed
    press(app, pygame.K_r)
    assert app.game.state == READY and app.game.seed == seed
    app.show_page("High scores")
    assert app.page_items()[0].startswith("Slalom time trial: 5")


def test_the_time_is_up(app):
    app.start(Rules(gates=0), "", "endless", seed=4)
    go(app)
    app.game.tally.passed, app.game.clock = 3, 0.05
    run_for(app, 2)
    assert app.spoken[-1].startswith("Time is up. 30 points, 3 gates passed")
    assert app.records == {"endless": 30}
    press(app, pygame.K_RETURN)
    assert app.page == "Main menu"


def test_every_kind_of_run_starts_and_draws(app):
    for page in ("Main menu", "Custom run", "Practice"):
        for line in main.App.PAGES[page]:
            if line in app.actions():
                app.leave_game()
                app.page, app.choice = page, main.App.PAGES[page].index(line)
                app.key(pygame.K_RETURN)
                assert app.page == "game", line
                press(app, pygame.K_SPACE)
                app.key(pygame.K_UP)
                for _ in range(20):
                    run_for(app, 0.6)
                    app.draw()
                app.key_up(pygame.K_UP)
