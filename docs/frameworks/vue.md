# Vue Guide

Use `<script setup>` and the Composition API for new code unless the project consistently uses the Options API. Keep derived values in `computed`, use watchers only for side effects with cleanup, and avoid losing reactivity through destructuring. Make props, emits, and `v-model` contracts explicit, and use Pinia for shared client state only.

**Canonical guidance:** the [`vue-development`](../../skills/vue-development/SKILL.md) skill and its references. This page is an overview; when they differ, the skill is authoritative.

Last reviewed against Vue 3.5 (December 2026). Always confirm behavior for the version installed in your project.
