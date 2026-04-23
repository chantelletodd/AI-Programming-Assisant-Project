import {createRouter, createWebHistory} from 'vue-router';
import History from '../History.vue';
import EditorView from '../EditorView.vue';
import LandingPage from '../LandingPage.vue';


const routes = [
    {
        path: '/history',
        component: History
    },
    {
        path: '/',
        component: EditorView

    },
    {
        path: '/landing',
        component: LandingPage
    }
];

const router = createRouter({
    history: createWebHistory(),
    routes,
});

export default router;