//! Example `component` extension for the WIT v0.4.0
//! `component-extension` world: two `components.json` style token
//! packs plus a declarative `status.badge` chrome slot override.
//! No Nyawit SDK: bindings come from `wit-bindgen` over
//! `wit/nyawit.wit`. The manifest declares the slot as a view whose
//! id is `status.badge` (host view locations are sidebar/panel/tab/
//! dialog/settings/window; the slot is matched by view id).

wit_bindgen::generate!({ path: "wit", world: "component-extension" });

use crate::nyawit::extensions::host::{UiDirection, UiNode};

struct Component;

impl Guest for Component {
    fn render_component(
        component_id: String,
        _props_json: String,
    ) -> Result<UiTree, String> {
        let label = match component_id.as_str() {
            "status.badge" => "Style Pack Active",
            other => other,
        };
        Ok(UiTree {
            root: 0,
            nodes: vec![UiNode {
                kind: "badge".to_owned(),
                text: Some(label.to_owned()),
                action_id: None,
                direction: UiDirection::Row,
                children: Vec::new(),
            }],
        })
    }

    fn on_component_event(_event: UiEvent) -> Result<Option<UiTree>, String> {
        Ok(None)
    }
}

export!(Component);
