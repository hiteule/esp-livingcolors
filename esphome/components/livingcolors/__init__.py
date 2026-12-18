import esphome.config_validation as cv
import esphome.codegen as cg
from esphome.components import light
from esphome.components.light.effects import register_effect, validate_effects
from esphome.const import (
    CONF_EFFECTS,
    CONF_LIGHT_ID,
    CONF_NAME,
)

CODEOWNERS = ["@hiteule"]
DEPENDENCIES = [ ]
AUTO_LOAD = [ ]
MULTI_CONF = False

ns = cg.esphome_ns.namespace("livingcolors")
LivingColorsComponent = ns.class_("LivingColorsComponent", light.LightOutput, cg.Component)
LivingColorsCycleLightEffect = ns.class_("LivingColorsCycleLightEffect", light.LightEffect)


@register_effect("livingcolors_cycle", LivingColorsCycleLightEffect, "Color cycle", {})
async def livingcolors_cycle_to_code(config, effect_id):
    return cg.new_Pvariable(effect_id, config[CONF_NAME])

CONFIG_SCHEMA = cv.All(
  light.LIGHT_SCHEMA.extend(
    {
      cv.GenerateID(CONF_LIGHT_ID): cv.declare_id(LivingColorsComponent),
      cv.Optional(CONF_EFFECTS, default=[{"livingcolors_cycle": {}}]): validate_effects(
        ["livingcolors_cycle"]
      ),
    }
  )
  .extend(cv.COMPONENT_SCHEMA)
)

async def to_code(config):
    var = cg.new_Pvariable(config[CONF_LIGHT_ID])
    await cg.register_component(var, config)
    await light.register_light(var, config)
