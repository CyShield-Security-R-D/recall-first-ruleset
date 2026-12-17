from vygl_rules.eval.patchmap import PatchMap

VULN = "\n".join(["l1", "l2", 'q = "SELECT " + x', "cur.execute(q)", "l5", "l6"])


def test_identical_files_map_line_for_line():
    pm = PatchMap(VULN, VULN)
    im = pm.image(4, 4)
    assert (im.start, im.end, im.kind) == (4, 4, "unchanged") and pm.similarity == 1.0


def test_replaced_site_maps_to_whole_replacement():
    fix = "\n".join(["l1", "l2", "x = int(x)", 'q = "SELECT %s"', "cur.execute(q, (x,))",
                     "l5", "l6"])
    im = PatchMap(VULN, fix).image(4, 4)
    assert (im.start, im.end, im.kind) == (3, 5, "modified")


def test_guard_inserted_before_unchanged_sink_is_part_of_the_image():
    fix = "\n".join(["l1", "l2", 'q = "SELECT " + x', "if not ok(x): abort()",
                     "cur.execute(q)", "l5", "l6"])
    im = PatchMap(VULN, fix).image(4, 4)
    assert (im.start, im.end, im.kind) == (4, 5, "modified")


def test_deleted_site_maps_to_empty_insertion_point():
    fix = "\n".join(["l1", "l2", "l5", "l6"])
    im = PatchMap(VULN, fix).image(3, 4)
    assert im.kind == "deleted" and im.size == 0 and im.start == 3


def test_whitespace_only_changes_are_unchanged():
    fix = VULN.replace("cur.execute(q)", "cur.execute(q)   ")
    assert PatchMap(VULN, fix).image(4, 4).kind == "unchanged"


def test_opcodes_are_recorded_for_audit():
    fix = VULN.replace("cur.execute(q)", "cur.execute(q, ())")
    im = PatchMap(VULN, fix).image(4, 4)
    assert im.opcodes and im.opcodes[0][0] == "replace"
