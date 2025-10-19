/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: '#018c52',
        'primary-hover': '#016d3f',
        'primary-light': '#e8f5f0',
        'text-dark': '#333333',
        'text-medium': '#666666',
        'text-light': '#999999',
        'border-gray': '#E0E0E0',
        'bg-light': '#F5F5F5',
        success: '#018c52',
        warning: '#FFA726',
        error: '#E53935',
        info: '#42A5F5',
      },
      fontFamily: {
        sans: ['Rubik', 'sans-serif'],
      },
    },
  },
  plugins: [],
}


