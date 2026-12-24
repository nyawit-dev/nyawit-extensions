//! Example `component` extension demonstrating `components.json` style token
//! packs alongside a declarative `status.badge` chrome slot override.

use nyawit_extension_api::{Extension, UiDirection, UiNode, UiTree, register_extension};

struct ComponentStylePack;

impl Extension for ComponentStylePack {
    fn new() -> Self {
        Self
    }

    fn render_component(
        &self,
        component_id: &str,
        _props_json: &str,
    ) -> Result<UiTree, String> {
        let label = match component_id {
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
}

register_extension!(ComponentStylePack);
