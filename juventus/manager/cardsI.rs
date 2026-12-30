use onenil_campaign::{
    exe::Exe,
    world::{League, World},
};
use onenil_desktop::{
    original_screen::*,
    player_panel::{draw, View},
};
use onenil_season::machine::Machine;
use std::sync::Arc;
fn line(p: &Page, i: usize) -> String {
    (1..=80)
        .map(|j| character(p.at(i, j).0))
        .collect::<String>()
        .trim_end()
        .to_string()
}
fn show(p: Page) {
    for i in 1..=25 {
        println!("{}", line(&p, i))
    }
}
fn main() {
    let l = League::load("ENGL-95.DAT").unwrap();
    let e = Arc::new(Exe::load("1-0.EXE").unwrap());
    let b = std::fs::read(std::env::args().nth(1).unwrap()).unwrap();
    let w = World::new(b.clone(), l.clone()).unwrap();
    let m = Machine::load(e.clone(), l, b).unwrap();
    let c = w.managed_club();
    println!(
        "{} {} {} {} {:?}",
        w.week(),
        w.cash(),
        c,
        w.position(c),
        w.league_row(c)
    );
    if c == 0 {
        return;
    }
    show(main_menu(&e, &w, "Juve", 1, 3).unwrap());
    show(statement(&e, &w).unwrap());
    for (i, &id) in w
        .squad_list(c)
        .iter()
        .chain(w.human_list(0).iter())
        .enumerate()
    {
        if id == 0 {
            continue;
        }
        let mut p = Page::default();
        draw(&mut p, &e, &m.world, id as usize, View::Details).unwrap();
        let mut s = Page::default();
        draw(&mut s, &e, &m.world, id as usize, View::Skills).unwrap();
        let bars = (2..=23)
            .map(|r| {
                (22..=54)
                    .filter(|&j| s.at(r, j).1 == 0x70)
                    .count()
                    .to_string()
            })
            .collect::<Vec<_>>()
            .join(",");
        println!(
            "PLAYER|{}|{}|{}|{}",
            i + 1,
            w.label(id),
            bars,
            if onenil_season::week::eligibility::cannot_play(&m.world, id) {
                "out"
            } else {
                "ok"
            }
        );
        show(p)
    }
}
