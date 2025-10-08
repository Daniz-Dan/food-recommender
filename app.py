import streamlit as st
import pandas as pd
import random
import time

# --- 1. Corpus for Generative AI (and Rule-Based System) ---
# A more extensive sample corpus. In a real app, this would come from a database, CSV, or API.
recipes_data = [
    {"name": "Vegetable Stir-fry", "cuisine": "Asian", "meal_type": "Dinner", "dietary_tags": ["vegetarian", "vegan", "gluten-free"], "allergens": [], "main_ingredient": "mixed vegetables", "ingredients": ["broccoli", "carrots", "bell pepper", "soy sauce (GF)", "rice", "ginger", "garlic", "sesame oil"], "instructions": "Chop veggies. Sauté ginger and garlic. Add veggies. Stir-fry. Add soy sauce. Serve with rice.", "prep_time": 15, "cook_time": 10, "skill_level": "beginner", "spicy": False, "sweet": False, "comfort_food": False, "quick_meal": True, "season": "any"},
    {"name": "Chicken Tikka Masala", "cuisine": "Indian", "meal_type": "Dinner", "dietary_tags": ["dairy_free_option"], "allergens": ["dairy"], "main_ingredient": "chicken", "ingredients": ["chicken breast", "yogurt", "garam masala", "tomatoes", "cream", "onion", "garlic", "ginger", "basmati rice"], "instructions": "Marinate chicken. Cook onion, garlic, ginger. Add spices, tomatoes. Simmer. Add chicken and cream. Serve with rice.", "prep_time": 20, "cook_time": 40, "skill_level": "intermediate", "spicy": True, "sweet": False, "comfort_food": True, "quick_meal": False, "season": "winter"},
    {"name": "Classic Spaghetti Bolognese", "cuisine": "Italian", "meal_type": "Dinner", "dietary_tags": [], "allergens": ["gluten"], "main_ingredient": "ground beef", "ingredients": ["ground beef", "spaghetti", "canned tomatoes", "onion", "garlic", "carrots", "celery", "red wine", "parmesan"], "instructions": "Brown beef. Sauté veggies. Add tomatoes, wine. Simmer. Serve with spaghetti and parmesan.", "prep_time": 20, "cook_time": 90, "skill_level": "intermediate", "spicy": False, "sweet": False, "comfort_food": True, "quick_meal": False, "season": "winter"},
    {"name": "Lentil Soup", "cuisine": "Mediterranean", "meal_type": "Lunch", "dietary_tags": ["vegetarian", "vegan", "gluten-free"], "allergens": [], "main_ingredient": "lentils", "ingredients": ["lentils", "carrots", "celery", "onion", "garlic", "vegetable broth", "spinach", "lemon"], "instructions": "Sauté veggies. Add lentils and broth. Simmer. Add spinach. Finish with lemon juice.", "prep_time": 15, "cook_time": 30, "skill_level": "beginner", "spicy": False, "sweet": False, "comfort_food": True, "quick_meal": True, "season": "winter"},
    {"name": "Breakfast Burrito", "cuisine": "Mexican", "meal_type": "Breakfast", "dietary_tags": ["vegetarian_option"], "allergens": ["dairy", "eggs"], "main_ingredient": "eggs", "ingredients": ["eggs", "tortillas", "black beans", "salsa", "cheese", "avocado", "bell pepper"], "instructions": "Scramble eggs. Cook beans and pepper. Assemble burritos with fillings.", "prep_time": 10, "cook_time": 10, "skill_level": "beginner", "spicy": True, "sweet": False, "comfort_food": True, "quick_meal": True, "season": "any"},
    {"name": "Caprese Salad", "cuisine": "Italian", "meal_type": "Lunch", "dietary_tags": ["vegetarian", "gluten-free"], "allergens": ["dairy"], "main_ingredient": "tomatoes", "ingredients": ["tomatoes", "mozzarella", "fresh basil", "balsamic glaze", "olive oil"], "instructions": "Slice tomatoes and mozzarella. Arrange with basil. Drizzle with oil and glaze.", "prep_time": 5, "cook_time": 0, "skill_level": "beginner", "spicy": False, "sweet": False, "comfort_food": False, "quick_meal": True, "season": "summer"},
    {"name": "Roasted Salmon with Asparagus", "cuisine": "American", "meal_type": "Dinner", "dietary_tags": ["gluten-free", "dairy-free"], "allergens": ["fish"], "main_ingredient": "salmon", "ingredients": ["salmon fillet", "asparagus", "lemon", "olive oil", "garlic powder", "dill"], "instructions": "Season salmon and asparagus. Roast in oven. Serve with lemon.", "prep_time": 10, "cook_time": 20, "skill_level": "intermediate", "spicy": False, "sweet": False, "comfort_food": False, "quick_meal": True, "season": "spring"},
    {"name": "Chocolate Chip Cookies", "cuisine": "American", "meal_type": "Dessert", "dietary_tags": ["vegetarian"], "allergens": ["gluten", "dairy", "eggs"], "main_ingredient": "chocolate chips", "ingredients": ["flour", "sugar", "butter", "eggs", "chocolate chips", "baking soda", "vanilla extract"], "instructions": "Cream butter and sugar. Add eggs, vanilla. Mix in dry ingredients, then chocolate chips. Bake.", "prep_time": 15, "cook_time": 12, "skill_level": "beginner", "spicy": False, "sweet": True, "comfort_food": True, "quick_meal": False, "season": "any"},
    {"name": "Pad Thai", "cuisine": "Thai", "meal_type": "Dinner", "dietary_tags": ["vegetarian_option", "gluten-free_option"], "allergens": ["peanuts", "shellfish", "eggs"], "main_ingredient": "rice noodles", "ingredients": ["rice noodles", "shrimp", "chicken", "eggs", "bean sprouts", "peanuts", "fish sauce", "tamarind paste", "lime"], "instructions": "Cook noodles. Sauté protein, eggs. Add noodles, sauce, sprouts. Top with peanuts.", "prep_time": 25, "cook_time": 15, "skill_level": "expert", "spicy": True, "sweet": True, "comfort_food": True, "quick_meal": False, "season": "any"},
    {"name": "Gazpacho", "cuisine": "Spanish", "meal_type": "Lunch", "dietary_tags": ["vegetarian", "vegan", "gluten-free", "dairy-free"], "allergens": [], "main_ingredient": "tomatoes", "ingredients": ["tomatoes", "cucumber", "bell pepper", "onion", "garlic", "olive oil", "red wine vinegar", "bread (optional, for thickening)"], "instructions": "Blend all ingredients until smooth. Chill thoroughly. Serve cold.", "prep_time": 20, "cook_time": 0, "skill_level": "beginner", "spicy": False, "sweet": False, "comfort_food": False, "quick_meal": True, "season": "summer"},
    {"name": "Shepherd's Pie", "cuisine": "British", "meal_type": "Dinner", "dietary_tags": [], "allergens": ["dairy"], "main_ingredient": "lamb", "ingredients": ["ground lamb", "potatoes", "peas", "carrots", "onion", "garlic", "beef broth", "butter", "milk"], "instructions": "Cook lamb and veggies. Add broth. Top with mashed potatoes. Bake until golden.", "prep_time": 30, "cook_time": 45, "skill_level": "intermediate", "spicy": False, "sweet": False, "comfort_food": True, "quick_meal": False, "season": "winter"},
    {"name": "Greek Salad", "cuisine": "Mediterranean", "meal_type": "Lunch", "dietary_tags": ["vegetarian", "gluten-free"], "allergens": ["dairy"], "main_ingredient": "feta", "ingredients": ["cucumber", "tomatoes", "red onion", "kalamata olives", "feta cheese", "oregano", "olive oil", "red wine vinegar"], "instructions": "Chop all veggies. Combine in a bowl. Add olives and feta. Dress.", "prep_time": 15, "cook_time": 0, "skill_level": "beginner", "spicy": False, "sweet": False, "comfort_food": False, "quick_meal": True, "season": "summer"},
    {"name": "Beef Tacos", "cuisine": "Mexican", "meal_type": "Dinner", "dietary_tags": ["gluten-free_option"], "allergens": ["dairy"], "main_ingredient": "ground beef", "ingredients": ["ground beef", "taco shells", "lettuce", "tomato", "cheese", "salsa", "sour cream", "taco seasoning"], "instructions": "Cook beef with seasoning. Prepare toppings. Assemble tacos.", "prep_time": 20, "cook_time": 15, "skill_level": "beginner", "spicy": True, "sweet": False, "comfort_food": True, "quick_meal": True, "season": "any"},
    {"name": "French Toast", "cuisine": "French", "meal_type": "Breakfast", "dietary_tags": ["vegetarian"], "allergens": ["gluten", "dairy", "eggs"], "main_ingredient": "bread", "ingredients": ["bread", "eggs", "milk", "vanilla", "cinnamon", "maple syrup", "berries"], "instructions": "Whisk eggs, milk, vanilla, cinnamon. Dip bread. Cook in pan. Serve with syrup and berries.", "prep_time": 10, "cook_time": 10, "skill_level": "beginner", "spicy": False, "sweet": True, "comfort_food": True, "quick_meal": True, "season": "any"},
    {"name": "Minestrone Soup", "cuisine": "Italian", "meal_type": "Lunch", "dietary_tags": ["vegetarian", "vegan_option"], "allergens": ["gluten"], "main_ingredient": "pasta", "ingredients": ["vegetable broth", "canned tomatoes", "pasta", "beans", "carrots", "celery", "zucchini", "parmesan (optional)"], "instructions": "Sauté veggies. Add broth, tomatoes, beans. Simmer. Add pasta and cook until done. Season.", "prep_time": 20, "cook_time": 30, "skill_level": "intermediate", "spicy": False, "sweet": False, "comfort_food": True, "quick_meal": False, "season": "winter"},
    {"name": "Chicken Curry", "cuisine": "Indian", "meal_type": "Dinner", "dietary_tags": [], "allergens": ["dairy"], "main_ingredient": "chicken", "ingredients": ["chicken thigh", "coconut milk", "curry paste", "onion", "garlic", "ginger", "bell peppers", "rice"], "instructions": "Cook chicken. Sauté aromatics. Add curry paste, coconut milk, veggies. Simmer. Serve with rice.", "prep_time": 25, "cook_time": 35, "skill_level": "intermediate", "spicy": True, "sweet": False, "comfort_food": True, "quick_meal": False, "season": "any"},
    {"name": "Lemon Herb Roasted Chicken", "cuisine": "American", "meal_type": "Dinner", "dietary_tags": ["gluten-free", "dairy-free"], "allergens": [], "main_ingredient": "whole chicken", "ingredients": ["whole chicken", "lemon", "rosemary", "thyme", "garlic", "potatoes", "carrots", "olive oil"], "instructions": "Season chicken with herbs, lemon, garlic. Roast with potatoes and carrots until cooked through.", "prep_time": 20, "cook_time": 90, "skill_level": "intermediate", "spicy": False, "sweet": False, "comfort_food": True, "quick_meal": False, "season": "any"},
    {"name": "Sushi Rolls", "cuisine": "Japanese", "meal_type": "Dinner", "dietary_tags": ["vegetarian_option", "gluten-free_option"], "allergens": ["fish", "shellfish", "soy"], "main_ingredient": "rice", "ingredients": ["sushi rice", "nori", "raw fish", "cucumber", "avocado", "soy sauce", "wasabi", "ginger"], "instructions": "Prepare sushi rice. Assemble rolls with nori, rice, fillings. Slice and serve.", "prep_time": 40, "cook_time": 0, "skill_level": "expert", "spicy": False, "sweet": False, "comfort_food": False, "quick_meal": False, "season": "any"},
    {"name": "Quinoa Salad", "cuisine": "Mediterranean", "meal_type": "Lunch", "dietary_tags": ["vegetarian", "vegan", "gluten-free", "dairy-free"], "allergens": [], "main_ingredient": "quinoa", "ingredients": ["quinoa", "cucumber", "tomatoes", "bell pepper", "chickpeas", "parsley", "lemon juice", "olive oil"], "instructions": "Cook quinoa. Chop veggies. Combine all ingredients with dressing.", "prep_time": 15, "cook_time": 15, "skill_level": "beginner", "spicy": False, "sweet": False, "comfort_food": False, "quick_meal": True, "season": "summer"},
    {"name": "Pancakes with Berries", "cuisine": "American", "meal_type": "Breakfast", "dietary_tags": ["vegetarian"], "allergens": ["gluten", "dairy", "eggs"], "main_ingredient": "flour", "ingredients": ["flour", "milk", "eggs", "baking powder", "sugar", "berries", "maple syrup"], "instructions": "Mix dry ingredients. Whisk wet ingredients. Combine. Cook on griddle. Serve with berries and syrup.", "prep_time": 10, "cook_time": 15, "skill_level": "beginner", "spicy": False, "sweet": True, "comfort_food": True, "quick_meal": True, "season": "any"},
]
recipes_corpus_df = pd.DataFrame(recipes_data)

# --- Generative AI Placeholder ---
# In a real application, you would replace this with an actual LLM call (e.g., OpenAI API, Hugging Face local model)
def generate_recipe_description(recipe_name, ingredients, instructions):
    """Simulates a generative AI creating an engaging description."""
    time.sleep(0.5) # Simulate API call delay
    prompts = [
        f"Imagine a delightful {recipe_name}, a perfect blend of fresh {ingredients[0]} and savory {ingredients[1]}. It's surprisingly easy to make!",
        f"Get ready for a culinary journey with this {recipe_name}! Featuring vibrant {ingredients[0]} and aromatic {ingredients[1]}, every bite is a pleasure.",
        f"Craving comfort? This {recipe_name} with hearty {ingredients[0]} and rich {ingredients[1]} is just what you need. Simple steps, incredible flavor."
    ]
    return random.choice(prompts)

def adapt_recipe_for_vegetarian(original_recipe):
    """Simulates generative AI adapting a recipe for vegetarian."""
    time.sleep(0.7) # Simulate API call delay
    if "chicken" in original_recipe['main_ingredient'] or "beef" in original_recipe['main_ingredient'] or "lamb" in original_recipe['main_ingredient']:
        return (f"**Vegetarian Adaptation Suggestion (AI):**\n"
                f"For {original_recipe['name']}, try replacing {original_recipe['main_ingredient']} "
                f"with firm tofu, tempeh, or chickpeas. For instance, in your "
                f"'{original_recipe['name']}' you could use sautéed mushrooms instead of "
                f"ground beef/lamb for a delicious meatless version. "
                f"Adjust cooking times accordingly.")
    return "This recipe is already vegetarian or easily adaptable without major changes."

# Helper for Rule 20: Fallback recommendations
def _fallback_recommendations(corpus_df, trigger_rule_name=""):
    st.warning(f"No recipes found matching all criteria after rule '{trigger_rule_name}'. Here are some popular quick options:")
    # Ensure there are recipes to sample from
    if not corpus_df.empty:
        quick_meals = corpus_df[corpus_df['quick_meal'] == True]
        if not quick_meals.empty:
            return quick_meals.sample(min(3, len(quick_meals))).reset_index(drop=True)
        else: # If no quick meals, just return some random ones
            return corpus_df.sample(min(3, len(corpus_df))).reset_index(drop=True)
    return pd.DataFrame() # Return empty if corpus itself is empty

# --- 2. Rule-Based Recommendation Logic (20 Rules) ---
def get_recommendations(user_prefs, corpus_df):
    filtered_recipes = corpus_df.copy()

    # Rule 1: Filter by Meal Type
    if user_prefs["meal_type"] != "Any":
        filtered_recipes = filtered_recipes[filtered_recipes['meal_type'].str.lower() == user_prefs["meal_type"].lower()]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Meal Type")

    # Rule 2: Vegetarian Preference
    if "vegetarian" in user_prefs["dietary_pref"]:
        filtered_recipes = filtered_recipes[filtered_recipes['dietary_tags'].apply(lambda x: 'vegetarian' in x)]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Vegetarian Preference")

    # Rule 3: Vegan Preference
    if "vegan" in user_prefs["dietary_pref"]:
        filtered_recipes = filtered_recipes[filtered_recipes['dietary_tags'].apply(lambda x: 'vegan' in x)]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Vegan Preference")

    # Rule 4: Gluten-Free Preference
    if "gluten-free" in user_prefs["dietary_pref"]:
        # Check if 'gluten-free' is explicitly tagged or if 'gluten-free_option' is available
        filtered_recipes = filtered_recipes[filtered_recipes['dietary_tags'].apply(lambda x: 'gluten-free' in x or 'gluten-free_option' in x)]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Gluten-Free Preference")

    # Rule 5: Dairy-Free Preference
    if "dairy-free" in user_prefs["dietary_pref"]:
        filtered_recipes = filtered_recipes[filtered_recipes['dietary_tags'].apply(lambda x: 'dairy-free' in x or 'dairy_free_option' in x)]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Dairy-Free Preference")

    # Rule 6: Allergy Exclusion - Peanuts
    if "peanuts" in user_prefs["allergies"]:
        filtered_recipes = filtered_recipes[~filtered_recipes['allergens'].apply(lambda x: 'peanuts' in x)]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Peanut Allergy Exclusion")

    # Rule 7: Allergy Exclusion - Gluten (stronger exclusion if not just a preference)
    if "gluten" in user_prefs["allergies"]:
        filtered_recipes = filtered_recipes[~filtered_recipes['allergens'].apply(lambda x: 'gluten' in x)]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Gluten Allergy Exclusion")

    # Rule 8: Allergy Exclusion - Dairy
    if "dairy" in user_prefs["allergies"]:
        filtered_recipes = filtered_recipes[~filtered_recipes['allergens'].apply(lambda x: 'dairy' in x)]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Dairy Allergy Exclusion")

    # Rule 9: Allergy Exclusion - Fish
    if "fish" in user_prefs["allergies"]:
        filtered_recipes = filtered_recipes[~filtered_recipes['allergens'].apply(lambda x: 'fish' in x)]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Fish Allergy Exclusion")

    # Rule 10: Ingredient Inclusion (at least one user ingredient present)
    if user_prefs["ingredients_list"]:
        # Only apply if ingredients are actually provided
        filtered_recipes = filtered_recipes[filtered_recipes['ingredients'].apply(
            lambda x: any(item.lower() in [i.lower() for i in x] for item in user_prefs["ingredients_list"])
        )]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Ingredient Inclusion")


    # Rule 11: Cuisine Preference
    if user_prefs["cuisine_pref"] != "Any":
        filtered_recipes = filtered_recipes[filtered_recipes['cuisine'].str.lower() == user_prefs["cuisine_pref"].lower()]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Cuisine Preference")

    # Rule 12: Cooking Skill Level - Beginner
    if user_prefs["cooking_skill"] == "beginner":
        filtered_recipes = filtered_recipes[filtered_recipes['skill_level'].isin(['beginner'])]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Beginner Skill Level")

    # Rule 13: Cooking Skill Level - Intermediate (includes beginner)
    elif user_prefs["cooking_skill"] == "intermediate":
        filtered_recipes = filtered_recipes[filtered_recipes['skill_level'].isin(['beginner', 'intermediate'])]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Intermediate Skill Level")

    # Rule 14: Quick Meal Preference (prep + cook time <= 45 min)
    if user_prefs["quick_meal_pref"]:
        filtered_recipes = filtered_recipes[(filtered_recipes['prep_time'] + filtered_recipes['cook_time']) <= 45]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Quick Meal Preference")

    # Rule 15: Comfort Food Preference
    if user_prefs["comfort_food_pref"]:
        filtered_recipes = filtered_recipes[filtered_recipes['comfort_food'] == True]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Comfort Food Preference")

    # Rule 16: Spicy Food Preference
    if user_prefs["spicy_pref"] == "Yes":
        filtered_recipes = filtered_recipes[filtered_recipes['spicy'] == True]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Spicy Food Preference (Yes)")
    elif user_prefs["spicy_pref"] == "No":
        filtered_recipes = filtered_recipes[filtered_recipes['spicy'] == False]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Spicy Food Preference (No)")

    # Rule 17: Sweet Food Preference (e.g., for dessert)
    if user_prefs["sweet_pref"] == "Yes":
        filtered_recipes = filtered_recipes[filtered_recipes['sweet'] == True]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Sweet Food Preference (Yes)")
    elif user_prefs["sweet_pref"] == "No":
        filtered_recipes = filtered_recipes[filtered_recipes['sweet'] == False]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Sweet Food Preference (No)")

    # Rule 18: Seasonality (simple example)
    if user_prefs["current_season"] == "Summer":
        filtered_recipes = filtered_recipes[filtered_recipes['season'].isin(['any', 'summer'])]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Summer Seasonality")
    elif user_prefs["current_season"] == "Winter":
        filtered_recipes = filtered_recipes[filtered_recipes['season'].isin(['any', 'winter'])]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Winter Seasonality")
    elif user_prefs["current_season"] == "Spring":
        filtered_recipes = filtered_recipes[filtered_recipes['season'].isin(['any', 'spring'])]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Spring Seasonality")
    elif user_prefs["current_season"] == "Autumn":
        filtered_recipes = filtered_recipes[filtered_recipes['season'].isin(['any', 'autumn'])]
        if filtered_recipes.empty: return _fallback_recommendations(corpus_df, "Autumn Seasonality")

    # Rule 19: Prioritize recipes with more matching ingredients
    if user_prefs["ingredients_list"] and not filtered_recipes.empty:
        def count_matching_ingredients(recipe_ingredients, user_ingredients):
            return sum(1 for item in user_ingredients if item.lower() in [i.lower() for i in recipe_ingredients])
        filtered_recipes['match_score'] = filtered_recipes['ingredients'].apply(
            lambda x: count_matching_ingredients(x, user_prefs["ingredients_list"])
        )
        filtered_recipes = filtered_recipes.sort_values(by='match_score', ascending=False)
        # Drop the temporary score column if not needed for display
        filtered_recipes = filtered_recipes.drop(columns=['match_score'])

    # Rule 20: Fallback/Default - If no specific match, recommend popular quick meals or a random one.
    # This rule is implicitly handled by the `_fallback_recommendations` function if any rule makes the DF empty.
    # If the DF is still empty after all filters, the final `if filtered_recipes.empty` will catch it.
    if filtered_recipes.empty:
        return _fallback_recommendations(corpus_df, "All rules combined")

    return filtered_recipes.head(5).reset_index(drop=True) # Return top 5 recommendations


# --- 3. Streamlit Interface ---
st.set_page_config(layout="wide", page_title="Intelligent Food Recommender")

st.title("🍽️ Intelligent Food Recommender")
st.markdown("---")

st.sidebar.header("Tell Us Your Preferences")

# Input fields for user preferences
meal_type = st.sidebar.selectbox(
    "What meal are you planning?",
    ["Any", "Breakfast", "Lunch", "Dinner", "Snack", "Dessert"]
)

dietary_pref = st.sidebar.multiselect(
    "Dietary Preferences",
    ["vegetarian", "vegan", "gluten-free", "dairy-free"]
)

allergies = st.sidebar.multiselect(
    "Any Allergies? (Excludes recipes with these)",
    ["peanuts", "nuts", "shellfish", "soy", "gluten", "dairy", "eggs", "fish"]
)

ingredients_have = st.sidebar.text_area(
    "What ingredients do you have? (comma-separated, e.g., 'chicken, broccoli, rice')",
    ""
)
ingredients_list = [ing.strip().lower() for ing in ingredients_have.split(',') if ing.strip()]

cuisine_pref = st.sidebar.selectbox(
    "Cuisine Preference",
    ["Any", "American", "Asian", "Indian", "Italian", "Japanese", "Mediterranean", "Mexican", "Thai", "Spanish", "British", "French"]
)

cooking_skill = st.sidebar.radio(
    "Your Cooking Skill Level",
    ["beginner", "intermediate", "expert"]
)

quick_meal_pref = st.sidebar.checkbox("Prefer quick meals (under 45 min total)?")
comfort_food_pref = st.sidebar.checkbox("Craving comfort food?")
spicy_pref = st.sidebar.radio("Do you like spicy food?", ["Any", "Yes", "No"])
sweet_pref = st.sidebar.radio("Do you prefer sweet dishes?", ["Any", "Yes", "No"])
current_season = st.sidebar.selectbox(
    "Current Season (for seasonal recommendations)",
    ["Any", "Spring", "Summer", "Autumn", "Winter"]
)

user_prefs = {
    "meal_type": meal_type,
    "dietary_pref": dietary_pref,
    "allergies": allergies,
    "ingredients_list": ingredients_list,
    "cuisine_pref": cuisine_pref,
    "cooking_skill": cooking_skill,
    "quick_meal_pref": quick_meal_pref,
    "comfort_food_pref": comfort_food_pref,
    "spicy_pref": spicy_pref,
    "sweet_pref": sweet_pref,
    "current_season": current_season
}

st.sidebar.markdown("---")
generate_button = st.sidebar.button("Get Recommendations 🚀")

st.markdown("## Your Personalized Recipe Suggestions")

if generate_button:
    if not recipes_corpus_df.empty: # Check if corpus itself is not empty
        with st.spinner("Finding delicious recommendations for you..."):
            recommendations = get_recommendations(user_prefs, recipes_corpus_df)

        if not recommendations.empty:
            for index, row in recommendations.iterrows():
                st.markdown(f"### {row['name']} 😋")
                st.write(f"**Cuisine:** {row['cuisine']} | **Meal Type:** {row['meal_type']}")
                st.write(f"**Dietary:** {', '.join(row['dietary_tags']) if row['dietary_tags'] else 'N/A'}")
                st.write(f"**Allergens:** {', '.join(row['allergens']) if row['allergens'] else 'None known'}")
                st.write(f"**Prep Time:** {row['prep_time']} min | **Cook Time:** {row['cook_time']} min | **Skill:** {row['skill_level'].capitalize()}")

                # Generative AI for engaging description
                st.markdown("#### About this Dish (AI Generated):")
                with st.spinner("Crafting a delightful description..."):
                    description = generate_recipe_description(row['name'], row['ingredients'], row['instructions'])
                    st.write(description)

                st.markdown("#### Ingredients:")
                st.markdown(f"- {'- '.join(row['ingredients'])}")

                st.markdown("#### Instructions:")
                st.write(row['instructions'])

                # Generative AI for adaptation (e.g., vegetarian version)
                if "vegetarian" in user_prefs["dietary_pref"] and not ("vegetarian" in row['dietary_tags'] or "vegan" in row['dietary_tags']):
                    st.markdown("#### Vegetarian Adaptation Suggestion:")
                    with st.spinner("Thinking about vegetarian alternatives..."):
                        veg_adaptation = adapt_recipe_for_vegetarian(row)
                        st.info(veg_adaptation)

                st.markdown("---")
        else:
            # This case should ideally be caught by _fallback_recommendations,
            # but as a final safety net for an empty DataFrame from it.
            st.info("No recipes found matching your criteria. Please adjust your preferences or try a broader search!")
    else:
        st.error("The recipe corpus is empty! Please add some recipes to the `recipes_data` list.")


st.markdown("---")
st.caption("Powered by Rule-Based Logic and Generative AI (placeholder).")