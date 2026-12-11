//! Links detected ▽ marks to the page they were found on (page number, page name, page type).
//!
//! Page-name → floor code follows the same rules as `js/shared/level-master-read.js`
//! (codes B<n> F<n> F<n>M RF RF<n>). A name that does not state a floor gives `None`
//! — never a guess (e.g. "ชั้นล่าง" stays `None`: GF vs F1 is still an open decision).

use crate::Mark;
use serde::{Deserialize, Serialize};

#[derive(Debug, Clone, Deserialize)]
pub struct PageInput {
    pub page: u32,
    pub image: String,
    /// Printed page / plan title, e.g. "ผัง คาน,พื้นชั้นที่ 3" or "รูปตัด A-A".
    pub name: String,
    /// Page type from routing, e.g. "arch_elevation_section", "detail_column", "plan_structure".
    #[serde(default, rename = "type")]
    pub page_type: Option<String>,
}

#[derive(Debug, Clone, Serialize)]
pub struct LinkedMark {
    #[serde(flatten)]
    pub mark: Mark,
    /// Floor the mark belongs to, only when the page name itself states one.
    pub floor_level: Option<String>,
    pub floor_source: &'static str, // "page_name" | "unassigned"
}

#[derive(Debug, Clone, Serialize)]
pub struct PageResult {
    pub page: u32,
    pub name: String,
    #[serde(rename = "type")]
    pub page_type: Option<String>,
    /// Floor stated by the page name (None for section/detail pages that cover many floors).
    pub name_floor_level: Option<String>,
    pub count: usize,
    pub marks: Vec<LinkedMark>,
}

fn to_ascii_digits(s: &str) -> String {
    s.chars()
        .map(|c| match c {
            '๐'..='๙' => char::from_digit(c as u32 - '๐' as u32, 10).unwrap(),
            _ => c,
        })
        .collect()
}

/// First number appearing in `s` at or after char index `from` (ASCII or Thai digits).
fn first_number(s: &str) -> Option<u32> {
    let d: Vec<char> = to_ascii_digits(s).chars().collect();
    let start = d.iter().position(|c| c.is_ascii_digit())?;
    let n: String = d[start..].iter().take_while(|c| c.is_ascii_digit()).collect();
    n.parse().ok()
}

fn after<'a>(s: &'a str, key: &str) -> Option<&'a str> {
    s.find(key).map(|i| &s[i + key.len()..])
}

/// Floor code a plan/page title states by itself, else `None`.
pub fn floor_from_name(name: &str) -> Option<String> {
    let s = name.trim();
    if s.is_empty() {
        return None;
    }
    if let Some(rest) = after(s, "ใต้ดิน") {
        return Some(format!("B{}", first_number(rest).unwrap_or(1)));
    }
    if s.contains("ชั้นลอย") {
        // mezzanine needs its own number in the title ("ชั้นลอย" alone does not say which floor)
        return first_number(s).map(|n| format!("F{n}M"));
    }
    if let Some(rest) = after(s, "หลังคา") {
        return Some(match first_number(rest) {
            Some(n) => format!("RF{n}"),
            None => "RF".to_string(),
        });
    }
    if let Some(rest) = after(s, "ชั้นที่").or_else(|| after(s, "ชั้น")) {
        // the number must come right after the keyword (allow spaces / "ที่"), not later in the sentence
        let t = rest.trim_start();
        let t = t.strip_prefix("ที่").unwrap_or(t).trim_start();
        let lead: String = to_ascii_digits(t).chars().take_while(|c| c.is_ascii_digit()).collect();
        if !lead.is_empty() {
            return lead.parse::<u32>().ok().filter(|n| *n >= 1).map(|n| format!("F{n}"));
        }
    }
    None
}

pub fn link(page: &PageInput, marks: Vec<Mark>) -> PageResult {
    let name_floor = floor_from_name(&page.name);
    let linked: Vec<LinkedMark> = marks
        .into_iter()
        .map(|m| LinkedMark {
            mark: m,
            floor_level: name_floor.clone(),
            floor_source: if name_floor.is_some() { "page_name" } else { "unassigned" },
        })
        .collect();
    PageResult {
        page: page.page,
        name: page.name.clone(),
        page_type: page.page_type.clone(),
        name_floor_level: name_floor,
        count: linked.len(),
        marks: linked,
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn floors_from_plan_titles() {
        assert_eq!(floor_from_name("ผัง คาน,พื้นชั้นที่ 3").as_deref(), Some("F3"));
        assert_eq!(floor_from_name("แปลนพื้นชั้น 2").as_deref(), Some("F2"));
        assert_eq!(floor_from_name("ผังพื้นชั้นที่ ๔").as_deref(), Some("F4"));
        assert_eq!(floor_from_name("ผังชั้นใต้ดิน").as_deref(), Some("B1"));
        assert_eq!(floor_from_name("ผังชั้นใต้ดินที่ 2").as_deref(), Some("B2"));
        assert_eq!(floor_from_name("ผังชั้นหลังคา").as_deref(), Some("RF"));
        assert_eq!(floor_from_name("ผังหลังคาชั้น 2").as_deref(), Some("RF2"));
        assert_eq!(floor_from_name("ผังชั้นลอย 2").as_deref(), Some("F2M"));
    }

    #[test]
    fn names_that_do_not_state_a_floor_give_none() {
        assert_eq!(floor_from_name("รูปตัด A-A"), None);
        assert_eq!(floor_from_name("ผังชั้นลอย"), None);
        assert_eq!(floor_from_name("ผังชั้นล่าง"), None);
        assert_eq!(floor_from_name("ผังลานจอดรถ"), None);
        assert_eq!(floor_from_name("ชั้น 0"), None);
        assert_eq!(floor_from_name(""), None);
    }

    #[test]
    fn marks_get_the_page_floor_only_when_name_states_one() {
        let m = || crate::Mark { kind: "solid", x: 1, y: 2, w: 10, h: 9, tip: (5.0, 11.0), label_box: (11, 0, 60, 18), score: 0.9 };
        let plan = PageInput { page: 15, image: "p15.png".into(), name: "ผัง คาน,พื้นชั้นที่ 3".into(), page_type: Some("plan_structure".into()) };
        let r = link(&plan, vec![m()]);
        assert_eq!(r.name_floor_level.as_deref(), Some("F3"));
        assert_eq!(r.marks[0].floor_level.as_deref(), Some("F3"));
        assert_eq!(r.marks[0].floor_source, "page_name");

        let sec = PageInput { page: 30, image: "p30.png".into(), name: "รูปตัด A-A".into(), page_type: Some("arch_elevation_section".into()) };
        let r = link(&sec, vec![m(), m()]);
        assert_eq!(r.count, 2);
        assert!(r.marks.iter().all(|x| x.floor_level.is_none() && x.floor_source == "unassigned"));
    }
}
