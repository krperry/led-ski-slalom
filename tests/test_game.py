"""The rules of LED Ski Slalom, with no window, sound or real clock."""
import random

import pytest
from helpers import ROOT                                       # noqa: F401

from engine import TICK
from game import (FALL_TIME, FALLEN, GATE, LANES, LEVELS, LIVE, MPH, OVER,
                  PLAN, READY, ROUGH, ROUGH_LONG, ROUGH_SPEED, SIGHT,
                  SLOWEST, SNOWS, TREE, UP_AGAIN, Course, Game, Rules,
                  Thing, covers, turn_time, way_down)


def slope(*things, speed=20.0, lane=2, **rules):
    """A run that is on, with only these things on the slope."""
    rules.setdefault("gates", 5)
    game = Game(Rules(**rules), 7)
    game.course.gates = [t for t in things if t.kind == GATE]
    game.course.hazards = [t for t in things if t.kind != GATE]
    game.course.end = 10 ** 9
    if game.course.finish:
        game.course.finish = 1000
    game.begin()
    game.speed, game.lane = speed, lane
    game.take_events()
    return game


def kinds(game):
    return [event[0] for event in game.events]


# ---- skiing --------------------------------------------------------------
def test_lanes_and_their_edges():
    game = slope()
    for way, end in ((-1, 0), (1, LANES - 1)):
        for _ in range(7):
            game.steer(way)
            game.steer(0)
            game.update(0.6)
            assert 0 <= game.lane < LANES
        assert game.lane == end and ("edge", way) in game.events


def test_fast_skis_turn_slowly():
    assert turn_time(60) > turn_time(30) > turn_time(10)
    lanes = []
    for speed in (15, 45):
        game = slope(lane=0, speed=float(speed))
        game.steer(1)
        for _ in range(60):
            game.speed = float(speed)
            game.update(TICK)
        lanes.append(game.lane)
    assert lanes[0] > lanes[1] >= 1


def test_a_quick_second_tap_is_kept():
    game = slope(lane=0)
    for _ in range(2):
        game.steer(1)
        game.steer(0)
    assert game.lane == 1
    game.update(1)
    assert game.lane == 2


def test_gliding_tucking_and_the_snowplow():
    level = LEVELS["standard"]
    game = slope(speed=0.0)
    game.update(5)
    assert game.speed == level.glide
    game.lean(True, False)
    speeds = []
    for _ in range(12):
        game.update(1)
        speeds.append(game.speed)
    assert speeds == sorted(speeds) and speeds[-1] == level.top
    game.lean(False, False)
    game.update(1)
    assert level.glide < game.speed < level.top      # momentum
    game.update(9)
    assert game.speed == level.glide
    game.lean(True, True)                            # the plow is stronger
    game.update(3)
    assert game.speed == SLOWEST


def test_snow_changes_turning_braking_and_top_speed():
    plowed, tops = {}, {}
    for snow in SNOWS:
        game = slope(speed=50.0, snow=snow)
        game.lean(False, True)
        game.update(0.5)
        plowed[snow] = game.speed
        game.lean(True, False)
        game.update(30)
        tops[snow] = game.speed
    assert plowed["powder"] < plowed["packed"] < plowed["icy"]
    assert tops["powder"] < tops["packed"] < tops["icy"]
    assert SNOWS["icy"].turn > SNOWS["packed"].turn


def test_nothing_happens_before_the_start():
    game = Game(Rules(), 1)
    game.lean(True, False)
    game.steer(1)
    game.update(5)
    assert game.state == READY and game.lane == 2 and game.far == 0
    assert game.time == 0 and not game.events


# ---- gates ---------------------------------------------------------------
def test_passing_and_missing_gates():
    game = slope(Thing(GATE, 2, 2), Thing(GATE, 4, 6), Thing(GATE, 0, 10))
    game.update(8)
    assert [e for e in game.events if e[0] in ("passed", "missed")] == [
        ("passed", 2), ("missed", 1), ("missed", -1)]
    assert game.points == 10 and game.penalty == 6
    assert game.total == pytest.approx(game.time + 6)
    assert game.tally.best_row == 1 and game.tally.row == 0


def test_the_gate_counts_the_lane_you_are_in_when_you_reach_it():
    for turn_at, passed in ((0.98, 1), (1.02, 0)):
        game = slope(Thing(GATE, 3, 2), speed=20.0, level="easy")
        for _ in range(110):
            game.speed = 20.0
            if game.ticks == round(turn_at * 100):
                game.steer(1)
                game.steer(0)
            game.update(TICK)
        assert game.tally.passed == passed


def test_penalties_follow_the_level():
    for name, level in LEVELS.items():
        game = slope(Thing(GATE, 0, 2), level=name)
        game.update(3)
        assert game.penalty == level.miss


# ---- trees and rough snow ------------------------------------------------
def test_a_tree_costs_speed_and_time_but_not_the_run():
    game = slope(Thing(TREE, 2, 4), Thing(GATE, 2, 8))
    game.update(2)
    assert game.state == FALLEN and game.speed == 0
    assert kinds(game) == ["fall"] and game.tally.falls == 1
    far, time = game.far, game.time
    game.steer(1)
    game.update(FALL_TIME / 2)
    assert game.far == far and game.lane == 2 and game.time > time
    game.steer(0)
    while game.state == FALLEN:
        game.update(TICK)
    assert game.speed == pytest.approx(UP_AGAIN, abs=0.3)
    game.update(5)
    assert game.tally.falls == 1 and game.tally.passed == 1


def test_turning_into_a_tree_beside_you_is_a_fall():
    game = slope(Thing(TREE, 3, 1), speed=10.0)
    while game.far < 0.8:
        game.update(TICK)
    game.steer(1)
    assert game.state == FALLEN


def test_rough_snow_slows_you_and_your_turns():
    game = slope(Thing(ROUGH, 2, 4), speed=28.0)
    while not game.in_rough:
        game.update(TICK)
    game.update(0.5)
    assert game.speed == ROUGH_SPEED and "rough" in kinds(game)
    game.steer(-1)
    assert game.turn_wait > turn_time(ROUGH_SPEED) * 1.5
    game.steer(0)
    game.update(1)
    assert game.speed > ROUGH_SPEED and "smooth" in kinds(game)


def test_the_warning_is_only_for_a_near_tree_in_your_lane():
    assert slope(Thing(TREE, 2, 3), speed=40.0).danger
    assert not slope(Thing(TREE, 1, 3), speed=40.0).danger
    assert not slope(Thing(TREE, 2, 9), speed=40.0).danger
    assert not slope(Thing(ROUGH, 2, 3), speed=40.0).danger


def test_only_what_is_in_the_picture_is_known():
    game = slope(Thing(TREE, 2, SIGHT + 1), Thing(GATE, 1, SIGHT + 2))
    assert game.next_gate() is None and not game.in_sight()
    assert game.hazard(2) is None
    while game.far < 2.1:
        game.update(TICK)
    assert game.next_gate() and len(game.in_sight()) == 2


# ---- the course ----------------------------------------------------------
@pytest.mark.parametrize("snow", SNOWS)
@pytest.mark.parametrize("name", LEVELS)
def test_every_course_can_be_skied_without_a_mistake(name, snow):
    """A skier who follows the planner's way passes every gate."""
    level, falls = LEVELS[name], 0
    for seed in range(5):
        game = Game(Rules(name, 30, snow), seed)
        course = game.course
        game.begin()
        way, lane, start = [], 2, 0
        for gate in course.gates:
            between = [t for t in course.hazards if start < t.at < gate.at]
            part = way_down(between, lane, start, gate.at, gate.lane,
                            level.course, SNOWS[snow].turn)
            assert part, (seed, gate)
            way += part[1:]
            lane, start = gate.lane, gate.at
        while game.state != OVER:
            game.speed = level.course
            planned = way[min(len(way) - 1, round(game.far / PLAN))]
            if planned != game.lane:
                game.steer(1 if planned > game.lane else -1)
                game.steer(0)
            game.update(TICK)
        assert game.tally.missed == 0 and game.tally.passed == 30
        falls += game.tally.falls
        assert "rough" not in kinds(game)
    assert falls == 0


def test_a_course_that_works_at_one_speed_works_at_every_slower_one():
    for seed in range(4):
        course = Course(Rules("challenging", 30), seed)
        lane, start = 2, 0
        for gate in course.gates:
            between = [t for t in course.hazards if start < t.at < gate.at]
            for speed in (10, 18, 26, 34):
                assert way_down(between, lane, start, gate.at, gate.lane,
                                speed)
            lane, start = gate.lane, gate.at


def test_the_planner_knows_when_there_is_no_way():
    wall = [Thing(TREE, lane, 6) for lane in range(LANES)]
    assert way_down(wall, 2, 0, 10, None, 20) is None
    assert way_down(wall[1:], 2, 0, 10, 0, 20)
    assert way_down([], 0, 0, 5, 4, 60) is None


def test_what_a_course_is_made_of():
    for name, level in LEVELS.items():
        course = Course(Rules(name, 40), 3)
        gates = course.gates
        assert len(gates) == 40 and course.finish > gates[-1].at
        gaps = {b.at - a.at for a, b in zip(gates, gates[1:])}
        assert min(gaps) >= level.gap[0] and max(gaps) <= level.gap[1]
        assert {g.lane for g in gates} == set(range(LANES))
        assert {t.kind for t in course.hazards} == {TREE, ROUGH}
        for gate in gates:                   # nothing stands in a gate
            assert not any(covers(t, gate.lane, gate.at)
                           for t in course.hazards)
    count = [sum(len(Course(Rules(n, 40), s).hazards) for s in range(5))
             for n in LEVELS]
    assert count == sorted(count) and count[0] < count[2]


def test_hazards_are_really_in_the_way():
    """Some stand where a skier who only follows the gates would go."""
    hit = 0
    for seed in range(10):
        game = Game(Rules("standard", 25), seed)
        game.begin()
        while game.state != OVER:
            gate = game.next_gate()
            way = (gate.lane > game.lane) - (gate.lane < game.lane) \
                if gate else 0
            game.steer(way)
            game.update(TICK)
        hit += game.tally.falls
    assert hit >= 10


def test_the_same_number_is_the_same_course():
    first, second = (Course(Rules(), 5) for _ in range(2))
    assert first.everything() == second.everything()
    assert first.everything() != Course(Rules(), 6).everything()


def test_an_endless_course_is_made_before_it_is_seen():
    game = Game(Rules(gates=0), 2)
    game.begin()
    game.clock = 1e9
    seen = set()
    before = 0.0
    while game.far < 600:
        for thing in game.in_sight():
            if thing not in seen:
                seen.add(thing)
                assert before == 0 or thing.at - before > SIGHT - 0.01
        before = game.far
        game.update(TICK)
    assert len(seen) > 60


# ---- the end -------------------------------------------------------------
def test_the_finish_and_the_time_that_counts():
    game = slope(Thing(GATE, 0, 2), speed=20.0)
    game.course.finish = 10
    game.update(10)
    assert game.state == OVER and game.why == "finish"
    assert game.total == pytest.approx(game.time + 3)
    time = game.time
    game.update(5)
    assert game.time == time


def test_an_endless_run_gives_time_for_gates_and_less_and_less():
    game = slope(*[Thing(GATE, 2, 2 * n) for n in range(1, 101)], gates=0)
    gains = []
    for _ in range(100):
        before, done = game.clock, game.tally.passed
        while game.tally.passed == done:
            before = game.clock
            game.update(TICK)
        gains.append(game.clock - before + TICK)
    assert gains[0] == pytest.approx(2.98, abs=0.01)
    assert gains == sorted(gains, reverse=True)
    assert gains[-1] == pytest.approx(1.5)
    game.course.gates = []
    game.tally.passed = game.tally.missed = 0
    game.clock = 11
    game.take_events()
    game.update(12)
    assert [e[1] for e in game.events if e[0] == "time"] == [
        10, 5, 4, 3, 2, 1]
    assert game.state == OVER and game.why == "time" and game.penalty == 0


@pytest.mark.parametrize("drill, seen", [
    ("slow gates", {GATE}), ("gates", {GATE}), ("hazards", {TREE, ROUGH}),
    ("slowly", {GATE, TREE, ROUGH})])
def test_what_each_practice_has(drill, seen):
    game, found, top = Game(Rules("easy", 0, drill=drill), 3), set(), 0
    game.begin()
    game.lean(True, False)
    for _ in range(12000):
        game.update(TICK)
        found |= {t.kind for t in game.in_sight()}
        top = max(top, game.speed)
    assert found == seen and game.state != OVER and game.penalty == 0
    assert (top <= 16) == (drill in ("slow gates", "slowly"))


def test_the_same_seed_and_presses_give_the_same_run():
    def play(seed, step):
        game = Game(Rules("challenging", 0), seed)
        game.clock, log, dice = 500, [], random.Random(1)
        game.begin()
        for _ in range(300):
            game.lean(dice.random() < 0.6, dice.random() < 0.1)
            game.steer(dice.choice((-1, 0, 0, 1)))
            for _ in range(round(0.3 / step)):
                game.update(step)
            log += game.take_events()
        return log, game.lane, game.points, game.far, game.clock
    assert play(4, 0.01) == play(4, 0.05) == play(4, 0.002)
    assert play(4, 0.01) != play(5, 0.01)


def test_a_rough_patch_is_known_until_it_ends():
    game = slope(Thing(ROUGH, 1, 3))
    while game.far < 3 + ROUGH_LONG - 0.5:
        game.update(TICK)
    assert game.hazard(1)
    while game.far < 3 + ROUGH_LONG + 0.1:
        game.update(TICK)
    assert game.hazard(1) is None and game.state == LIVE
    assert MPH == 10
