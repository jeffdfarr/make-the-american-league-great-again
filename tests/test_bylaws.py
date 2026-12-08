from mtalga.bylaws import parse_draftboard


def _board(results_r5, owners_r5):
    """A '2025 Picks' block (rounds 4-5): players table, repeated header,
    owners table. Round 4 is filler; the cases under test sit in round 5."""
    rows = [["2025 Picks"], ["4th", "", "5th"]]
    rows += [[str(n - 10), f"R4 player {n}", str(n), name] for n, name in results_r5]
    rows += [["4th", "", "5th"]]
    rows += [[str(n - 10), "Seth", str(n), name] for n, name in owners_r5]
    return rows


def test_long_trade_chain_keeps_the_right_drafter():
    rows = _board(
        [(41, "Trey Yesavage"), (42, "Drake Baldwin"), (43, "Bryce Rainer"), (49, "Sean Burke")],
        [(41, "Seth (Tessy)"),
         (42, "Tessy (Tyler (Sorgaard (Andy (Coirey (Tyler (Jason (Seth)))))))"),
         (43, "Seth (Jeff)"),
         (49, "Ben (Coirey (Tyler (Jason (Sorgaard (Tessy (Jason (Andy)))))))")],
    )
    board = parse_draftboard(rows)[0]
    picks = {p["num"]: p["owner"] for p in board["rounds"][1]["picks"]}
    assert picks[42] == "Drake Baldwin (Tessy)"
    assert picks[49] == "Sean Burke (Ben)"
    assert picks[41] == "Trey Yesavage (Seth)" and picks[43] == "Bryce Rainer (Seth)"


def test_long_free_text_is_still_ignored():
    note = "Side bet: loser of the Week 9 matchup buys the winner a steak dinner"
    rows = _board([(41, "Trey Yesavage")], [(41, note)])
    picks = parse_draftboard(rows)[0]["rounds"][1]["picks"]
    assert picks[0]["owner"] == "Trey Yesavage"        # no manager attached from the note
