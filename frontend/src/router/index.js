import {createRouter, createWebHistory} from 'vue-router';
import History from '../History.vue';
import EditorView from '../EditorView.vue';


const routes = [
    {
        path: '/history',
        component: History
    },
    {
        path: '/',
        component: EditorView
    }
];

const router = createRouter({
    history: createWebHistory(),
    routes,
});

export default router;