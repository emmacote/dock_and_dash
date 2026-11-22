<script setup lang="ts">

import type { Image } from "../types.ts";

const props = defineProps<{
    images: Image[]
}>();

</script>

<template>

<h3>Images</h3>

        <div v-for="image in images">
            <ul class="list-group list-group">
                <li class="list-group-item"> <b>ID</b>: {{ image.Id }}</li>
                <li class="list-group-item"> <b>Created</b>: {{ image.Created }}</li>
                <li class="list-group-item"> <b>OS</b>: {{  image.Os }}</li>
                <li class="list-group-item">  <b>Architecture</b>: {{  image.Architecture }}</li>
                <li class="list-group-item"><b>Comment</b>: {{  image.Comment }}</li>
            </ul>
            <br />
            <hr />
            <br />
        </div>


</template>


<style scoped land="css"></style>