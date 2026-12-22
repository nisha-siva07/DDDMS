
/* =====================================================
   DDDMS - Main JavaScript
   District Doctor Database Management System
===================================================== */

"use strict";

document.addEventListener("DOMContentLoaded", () => {

    console.log("DDDMS application loaded successfully.");

    // ---------- DOM Elements ----------

    const menuToggle = document.querySelector(".menu-toggle");
    const navigation = document.querySelector("#main-navigation");
    const header = document.querySelector(".site-header");
    const backToTop = document.getElementById("back-to-top");
    const yearElement = document.getElementById("current-year");

    const prefersReducedMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    ).matches;


    // ---------- Mobile Navigation ----------

    function closeNavigation() {

        if (!menuToggle || !navigation) return;

        navigation.classList.remove("active");
        menuToggle.classList.remove("active");

        document.body.classList.remove("menu-open");

        menuToggle.setAttribute("aria-expanded", "false");
        menuToggle.setAttribute("aria-label", "Open navigation");

    }


    function openNavigation() {

        if (!menuToggle || !navigation) return;

        navigation.classList.add("active");
        menuToggle.classList.add("active");

        document.body.classList.add("menu-open");

        menuToggle.setAttribute("aria-expanded", "true");
        menuToggle.setAttribute("aria-label", "Close navigation");

    }


    if (menuToggle && navigation) {

        menuToggle.setAttribute("aria-expanded", "false");
        menuToggle.setAttribute("aria-label", "Open navigation");

        menuToggle.addEventListener("click", (event) => {

            event.stopPropagation();

            const isOpen = navigation.classList.contains("active");

            if (isOpen) {
                closeNavigation();
            } else {
                openNavigation();
            }

        });


        // Close after selecting a navigation link

        navigation.querySelectorAll("a").forEach(link => {

            link.addEventListener("click", () => {
                closeNavigation();
            });

        });


        // Close when clicking outside

        document.addEventListener("click", event => {

            if (
                navigation.classList.contains("active") &&
                !navigation.contains(event.target) &&
                !menuToggle.contains(event.target)
            ) {
                closeNavigation();
            }

        });


        // Close using Escape key

        document.addEventListener("keydown", event => {

            if (event.key === "Escape") {
                closeNavigation();
            }

        });


        // Close when switching to desktop layout

        window.addEventListener("resize", () => {

            if (window.innerWidth > 768) {
                closeNavigation();
            }

        });

    }


    // ---------- Current Year ----------

    if (yearElement) {

        yearElement.textContent = new Date().getFullYear();

    }


    // ---------- Smooth Section Navigation ----------

    document.querySelectorAll('a[href^="#"]').forEach(link => {

        link.addEventListener("click", event => {

            const targetId = link.getAttribute("href");

            if (!targetId || targetId === "#") {
                return;
            }

            const targetElement = document.getElementById(
                targetId.substring(1)
            );

            if (!targetElement) {
                return;
            }

            event.preventDefault();

            targetElement.scrollIntoView({
                behavior: prefersReducedMotion ? "auto" : "smooth",
                block: "start"
            });

            history.replaceState(null, "", targetId);

        });

    });


    // ---------- Header Scroll Effect ----------

    function updateHeader() {

        if (!header) return;

        if (window.scrollY > 30) {
            header.classList.add("scrolled");
        } else {
            header.classList.remove("scrolled");
        }

    }


    // ---------- Back To Top ----------

    function updateBackToTop() {

        if (!backToTop) return;

        if (window.scrollY > 400) {
            backToTop.classList.add("visible");
        } else {
            backToTop.classList.remove("visible");
        }

    }


    if (backToTop) {

        backToTop.addEventListener("click", () => {

            window.scrollTo({
                top: 0,
                behavior: prefersReducedMotion ? "auto" : "smooth"
            });

        });

    }


    // ---------- Active Navigation Link ----------

    const sections = document.querySelectorAll(
        "#about, #features, #portals, #contact"
    );

    const navLinks = document.querySelectorAll(
        ".navigation a[href^='#']"
    );


    function updateActiveNavigation() {

        let currentSection = "";

        sections.forEach(section => {

            const sectionTop = section.offsetTop - 150;
            const sectionBottom = sectionTop + section.offsetHeight;

            if (
                window.scrollY >= sectionTop &&
                window.scrollY < sectionBottom
            ) {
                currentSection = section.getAttribute("id");
            }

        });


        navLinks.forEach(link => {

            const href = link.getAttribute("href");

            if (href === "#" + currentSection && currentSection) {

                link.classList.add("active");

            } else {

                link.classList.remove("active");

            }

        });

    }


    // ---------- Scroll Event ----------

    function handleScroll() {

        updateHeader();
        updateBackToTop();
        updateActiveNavigation();

    }


    window.addEventListener("scroll", handleScroll, {
        passive: true
    });


    // Initial page state

    handleScroll();


    // ---------- External Link Protection ----------

    document.querySelectorAll('a[target="_blank"]').forEach(link => {

        link.setAttribute("rel", "noopener noreferrer");

    });


    console.log("DDDMS navigation and homepage interactions initialized.");

});
