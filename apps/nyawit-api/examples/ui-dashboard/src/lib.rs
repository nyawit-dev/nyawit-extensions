//! Example `ui` extension for the WIT v0.4.0 `ui-extension` world,
//! demonstrating the declarative `UiTree` widgets (`card`, `input`,
//! `switch`, `checkbox`, `select`, `table`, `progress`, `tooltip`,
//! `canvas`) and `on-ui-event` handling. No Nyawit SDK: bindings come
//! from `wit-bindgen` over `wit/nyawit.wit`.

wit_bindgen::generate!({ path: "wit", world: "ui-extension" });

use crate::nyawit::extensions::host::{UiDirection, UiNode};

const SAMPLE_CHART_CANVAS: &str = r##"{"width":360,"height":110,"background":"#18241a","ops":[{"op":"rect","x":16,"y":58,"w":38,"h":36,"fill":"#7fb069","radius":4},{"op":"rect","x":70,"y":36,"w":38,"h":58,"fill":"#8fce6e","radius":4},{"op":"rect","x":124,"y":24,"w":38,"h":70,"fill":"#7fb069","radius":4},{"op":"rect","x":178,"y":48,"w":38,"h":46,"fill":"#d9a441","radius":4},{"op":"path","points":[[35,52],[89,30],[143,18],[197,42]],"color":"#e6f0e4","width":2},{"op":"circle","cx":143,"cy":18,"r":4,"fill":"#8fce6e"},{"op":"text","x":236,"y":26,"text":"p95: 142 ms","size":12,"color":"#e6f0e4"},{"op":"text","x":236,"y":48,"text":"uptime: 99.9%","size":12,"color":"#9db89a"}]}"##;

fn leaf(kind: &str, text: &str, action_id: Option<&str>) -> UiNode {
    UiNode {
        kind: kind.to_owned(),
        text: Some(text.to_owned()),
        action_id: action_id.map(str::to_owned),
        direction: UiDirection::Row,
        children: Vec::new(),
    }
}

fn build_dashboard(status_badge: &str, progress: &str) -> UiTree {
    UiTree {
        root: 0,
        nodes: vec![
            UiNode {
                kind: "card".to_owned(),
                text: None,
                action_id: None,
                direction: UiDirection::Column,
                children: vec![1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
            },
            leaf("heading", "API Health Dashboard", None),
            leaf("badge", status_badge, None),
            leaf("divider", "", None),
            leaf("progress", progress, None),
            leaf("canvas", SAMPLE_CHART_CANVAS, None),
            leaf(
                "table",
                "Service|Status|Latency\nauth|200 OK|41 ms\norders|200 OK|118 ms\nbilling|DEGRADED|284 ms",
                None,
            ),
            leaf("select", "Prod|Dev,Staging,Prod", Some("env")),
            leaf("input", "Filter service…|", Some("filter")),
            leaf("switch", "Auto-refresh|true", Some("auto_refresh")),
            leaf("checkbox", "Show slow endpoints|false", Some("show_slow")),
            leaf("button", "Refresh Metrics", Some("refresh")),
        ],
    }
}

struct Component;

impl Guest for Component {
    fn render_view(_view_id: String) -> Result<UiTree, String> {
        Ok(build_dashboard("Healthy", "84%"))
    }

    fn on_ui_event(event: UiEvent) -> Result<Option<UiTree>, String> {
        let label = match event.payload.as_deref() {
            Some(payload) => format!("Event: {} = {payload}", event.action_id),
            None => format!("Event: {}", event.action_id),
        };
        Ok(Some(build_dashboard(&label, "96%")))
    }
}

export!(Component);
