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
                <li class="list-group-item">
                    <b><a href="#" data-bs-toggle="collapse" :data-bs-target="`#repoTag${image.Id}`">
                        Repo Tags
                    </a></b>: 
                    <ul class="list-group collapse" :id="`repoTag${image.Id}`">
                        <li v-for="repoTag in image.RepoTags" class="list-group-item">
                            {{ repoTag }}
                        </li>
                    </ul>
                </li>
                <li class="list-group-item">
                    <b><a href="" data-bs-toggle="collapse" :data-bs-target="`#repoDigest${image.Id}`">
                        Repo Digests:
                    </a></b>
                    <ul class="list-group" :id="`repoDigest${image.Id}`">
                        <li v-for="repoDigest in image.RepoDigests" class="list-group-item"> 
                            {{ repoDigest }}
                        </li>
                    </ul>
                </li>
            </ul>
            <br />
            <hr />
            <br />
        </div>


</template>


<style scoped land="css"></style>