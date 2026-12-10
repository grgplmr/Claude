<?php
/**
 * Thème ADN Pied-Noir : fonctions minimales.
 *
 * @package adn-pied-noir
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'ADN_PN_VERSION', '0.1.0' );

/**
 * Supports du thème et feuille de style.
 */
function adn_pn_setup() {
	add_theme_support( 'editor-styles' );
	add_theme_support( 'responsive-embeds' );
	add_theme_support( 'post-thumbnails' );
	add_editor_style( 'style.css' );
}
add_action( 'after_setup_theme', 'adn_pn_setup' );

/**
 * Feuille de style du thème (ce que theme.json ne sait pas exprimer).
 */
function adn_pn_styles() {
	wp_enqueue_style(
		'adn-pied-noir',
		get_stylesheet_uri(),
		array(),
		ADN_PN_VERSION
	);
}
add_action( 'wp_enqueue_scripts', 'adn_pn_styles' );

/**
 * Catégorie de modèles propre au thème.
 */
function adn_pn_pattern_category() {
	register_block_pattern_category(
		'adn-pied-noir',
		array( 'label' => __( 'ADN Pied-Noir', 'adn-pied-noir' ) )
	);
}
add_action( 'init', 'adn_pn_pattern_category' );

/**
 * Allègement : pas de scripts d'émojis ni d'intégrations inutiles.
 */
function adn_pn_allegement() {
	remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
	remove_action( 'wp_print_styles', 'print_emoji_styles' );
	remove_action( 'admin_print_scripts', 'print_emoji_detection_script' );
	remove_action( 'admin_print_styles', 'print_emoji_styles' );
	remove_action( 'wp_head', 'wp_generator' );
}
add_action( 'init', 'adn_pn_allegement' );

/**
 * Couleur de la barre du navigateur sur mobile.
 */
function adn_pn_theme_color() {
	echo '<meta name="theme-color" content="#FAF4E7">' . "\n";
}
add_action( 'wp_head', 'adn_pn_theme_color', 2 );
